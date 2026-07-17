#!/usr/bin/env python3
"""Generate the lossless checklist data and semantic HTML from the locked Markdown.

This is a development helper only. The generated site has no Python or build-step
dependency at runtime and can be opened directly from index.html.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = ROOT / "source_markdown.md"
INDEX_PATH = ROOT / "index.html"
DATA_PATH = ROOT / "data" / "checklist.json"

EXPECTED = {
    "units": 10,
    "core_sections": 87,
    "core_knowledge_points": 504,
    "optional_sections": 4,
    "optional_knowledge_points": 20,
    "total_knowledge_points": 524,
    "unit_summaries": 10,
}

UNIT_RE = re.compile(r"^# Unit ([IVX]+): ")
NUMBERED_SECTION_RE = re.compile(r"^## ([IVX]+\.\d+) ")
KP_RE = re.compile(r"^- \[ \] (KP\d+): (.+)$")


def normalized_source() -> tuple[str, str]:
    source = SOURCE_PATH.read_text(encoding="utf-8").replace("\r\n", "\n")
    source_hash = hashlib.sha256(source.encode("utf-8")).hexdigest()
    return source, source_hash


def stable_token(value: str) -> str:
    token = value.lower().replace(".", "-")
    token = re.sub(r"[^a-z0-9-]+", "-", token)
    return token.strip("-")


def parse_source() -> dict:
    source, source_hash = normalized_source()
    academic_source = source.split("\n## Next Step Prompt", 1)[0].rstrip() + "\n"
    lines = academic_source.splitlines()

    data: dict = {
        "metadata": {
            "title": "",
            "academic_source": "source_markdown.md",
            "academic_source_sha256": source_hash,
            "counts": {},
            "progress_policy": "Core and optional Knowledge Points both count toward displayed progress.",
        },
        "introduction": {"title": "", "items": []},
        "units": [],
        "full_course_summary": None,
    }

    current_unit = None
    current_section = None
    current_container = None
    current_summary = None
    current_summary_group = None
    mode = "preamble"

    index = 0
    while index < len(lines):
        line = lines[index]

        if index == 0 and line.startswith("# "):
            data["metadata"]["title"] = line[2:]
            index += 1
            continue

        unit_match = UNIT_RE.match(line)
        if unit_match:
            roman = unit_match.group(1)
            current_unit = {
                "id": f"unit-{roman.lower()}",
                "roman": roman,
                "title": line[2:],
                "sections": [],
                "summary": None,
            }
            data["units"].append(current_unit)
            current_section = None
            current_container = None
            current_summary = None
            current_summary_group = None
            mode = "unit"
            index += 1
            continue

        if line == "# Full Course Summary":
            current_unit = None
            current_section = None
            current_container = None
            current_summary = {"id": "full-course-summary", "title": line[2:], "items": [], "groups": []}
            data["full_course_summary"] = current_summary
            current_summary_group = None
            mode = "full_summary"
            index += 1
            continue

        if line == "## How to Use This Checklist":
            data["introduction"]["title"] = line[3:]
            mode = "introduction"
            index += 1
            continue

        if line == "## Unit Summary":
            if current_unit is None:
                raise ValueError("Unit Summary appeared outside a Unit")
            current_summary = {
                "id": f"{current_unit['id']}-summary",
                "title": line[3:],
                "items": [],
                "groups": [],
            }
            current_unit["summary"] = current_summary
            current_summary_group = None
            current_section = None
            current_container = None
            mode = "unit_summary"
            index += 1
            continue

        numbered_match = NUMBERED_SECTION_RE.match(line)
        if numbered_match and current_unit is not None and mode == "unit":
            section_number = numbered_match.group(1)
            section = {
                "id": f"{current_unit['id']}-section-{stable_token(section_number)}",
                "number": section_number,
                "title": line[3:],
                "content": [],
            }
            current_unit["sections"].append(section)
            current_section = section
            current_container = section
            index += 1
            continue

        if line.startswith("### ") and mode == "unit":
            if current_section is None:
                raise ValueError(f"Subsection appeared before a numbered section: {line}")
            subsection_position = 1 + sum(
                1 for node in current_section["content"] if node["type"] == "subsection"
            )
            title = line[4:]
            optional = title.startswith("Optional Extension") or title.startswith("Optional Investigation")
            subsection = {
                "type": "subsection",
                "id": f"{current_section['id']}-subsection-{subsection_position}",
                "position": subsection_position,
                "title": title,
                "optional": optional,
                "items": [],
            }
            current_section["content"].append(subsection)
            current_container = subsection
            index += 1
            continue

        if line.startswith("### ") and mode == "unit_summary":
            current_summary_group = {"title": line[4:], "items": []}
            current_summary["groups"].append(current_summary_group)
            index += 1
            continue

        if line.startswith("## ") and mode == "full_summary":
            current_summary_group = {"title": line[3:], "items": []}
            current_summary["groups"].append(current_summary_group)
            index += 1
            continue

        kp_match = KP_RE.match(line)
        if kp_match:
            if current_container is None or current_unit is None or current_section is None:
                raise ValueError(f"Knowledge Point appeared outside a section: {line}")
            if index + 2 >= len(lines):
                raise ValueError(f"Incomplete Knowledge Point block: {line}")
            core_line = lines[index + 1]
            application_line = lines[index + 2]
            if not core_line.startswith("  - Core idea/formula: "):
                raise ValueError(f"Missing Core idea/formula line after: {line}")
            if not application_line.startswith("  - Key application: "):
                raise ValueError(f"Missing Key application line after: {line}")

            if current_container.get("type") == "subsection":
                item_position = len(current_container["items"]) + 1
                subsection_token = f"subsection-{current_container['position']}"
                optional = current_container["optional"]
                target_items = current_container["items"]
            else:
                item_position = 1 + sum(
                    1 for node in current_container["content"] if node["type"] == "knowledge_point"
                )
                subsection_token = "main"
                optional = False
                target_items = current_container["content"]

            item_id = (
                f"kp-{current_unit['id']}-{current_section['id'].removeprefix(current_unit['id'] + '-')}-"
                f"{subsection_token}-item-{item_position:02d}"
            )
            knowledge_point = {
                "type": "knowledge_point",
                "id": item_id,
                "position": item_position,
                "kp": kp_match.group(1),
                "title": kp_match.group(2),
                "core_idea_formula": core_line[4:],
                "key_application": application_line[4:],
                "optional": optional,
                "unit_id": current_unit["id"],
                "section_id": current_section["id"],
                "subsection_id": current_container["id"] if current_container.get("type") == "subsection" else None,
            }
            target_items.append(knowledge_point)
            index += 3
            continue

        if line.startswith("- "):
            item = line[2:]
            if mode == "introduction":
                data["introduction"]["items"].append(item)
            elif mode in {"unit_summary", "full_summary"}:
                target = current_summary_group["items"] if current_summary_group else current_summary["items"]
                target.append(item)
            else:
                raise ValueError(f"Unexpected bullet in {mode}: {line}")
            index += 1
            continue

        if mode == "full_summary" and re.match(r"^\d+\. ", line):
            if current_summary_group is None:
                raise ValueError(f"Numbered summary item appeared before a heading: {line}")
            current_summary_group["items"].append(line)
            index += 1
            continue

        if line:
            raise ValueError(f"Unparsed academic source line {index + 1}: {line}")
        index += 1

    validate_data(data)
    return data


def iter_knowledge_points(data: dict):
    for unit in data["units"]:
        for section in unit["sections"]:
            for node in section["content"]:
                if node["type"] == "knowledge_point":
                    yield node
                else:
                    yield from node["items"]


def validate_data(data: dict) -> None:
    all_items = list(iter_knowledge_points(data))
    core_sections = sum(
        1
        + sum(1 for node in section["content"] if node["type"] == "subsection" and not node["optional"])
        for unit in data["units"]
        for section in unit["sections"]
    )
    optional_sections = sum(
        1
        for unit in data["units"]
        for section in unit["sections"]
        for node in section["content"]
        if node["type"] == "subsection" and node["optional"]
    )
    core_items = sum(1 for item in all_items if not item["optional"])
    optional_items = sum(1 for item in all_items if item["optional"])
    actual = {
        "units": len(data["units"]),
        "core_sections": core_sections,
        "core_knowledge_points": core_items,
        "optional_sections": optional_sections,
        "optional_knowledge_points": optional_items,
        "total_knowledge_points": len(all_items),
        "unit_summaries": sum(1 for unit in data["units"] if unit["summary"]),
    }
    if actual != EXPECTED:
        raise ValueError(f"Academic baseline mismatch: expected {EXPECTED}, found {actual}")
    ids = [unit["id"] for unit in data["units"]]
    ids += [section["id"] for unit in data["units"] for section in unit["sections"]]
    ids += [
        node["id"]
        for unit in data["units"]
        for section in unit["sections"]
        for node in section["content"]
        if node["type"] == "subsection"
    ]
    ids += [item["id"] for item in all_items]
    if len(ids) != len(set(ids)):
        raise ValueError("Generated structural identifiers are not unique")
    data["metadata"]["counts"] = actual


def e(value: str) -> str:
    return html.escape(value, quote=True)


def render_navigation(data: dict) -> str:
    units_html = []
    for unit in data["units"]:
        links = []
        for section in unit["sections"]:
            links.append(f'<li><a href="#{e(section["id"])}">{e(section["title"])}</a>')
            subsection_links = [
                f'<li><a href="#{e(node["id"])}">{e(node["title"])}</a></li>'
                for node in section["content"]
                if node["type"] == "subsection"
            ]
            if subsection_links:
                links.append('<ul class="subsection-nav">' + "".join(subsection_links) + "</ul>")
            links.append("</li>")
        units_html.append(
            '<li class="unit-nav-item">'
            f'<a class="unit-nav-link" href="#{e(unit["id"])}">{e(unit["title"])}</a>'
            f'<ul class="section-nav">{"".join(links)}</ul>'
            "</li>"
        )
    return "".join(units_html)


def split_label(value: str) -> tuple[str, str]:
    label, separator, body = value.partition(": ")
    if not separator:
        return value, ""
    return label + ":", body


def render_knowledge_point(item: dict) -> str:
    core_label, core_body = split_label(item["core_idea_formula"])
    app_label, app_body = split_label(item["key_application"])
    optional_class = " optional-kp" if item["optional"] else ""
    subsection_id = item["subsection_id"] or ""
    return f"""
<article class="kp-item{optional_class}" id="{e(item['id'])}-card" data-item-id="{e(item['id'])}" data-subsection-id="{e(subsection_id)}">
  <div class="kp-check-row">
    <input class="kp-checkbox" type="checkbox" id="{e(item['id'])}" data-unit-id="{e(item['unit_id'])}">
    <label for="{e(item['id'])}"><span class="kp-number">{e(item['kp'])}:</span> {e(item['title'])}</label>
  </div>
  <p class="kp-line"><strong>{e(core_label)}</strong> {e(core_body)}</p>
  <p class="kp-line key-application"><strong>{e(app_label)}</strong> {e(app_body)}</p>
</article>"""


def render_subsection(subsection: dict) -> str:
    classes = "subsection optional-section" if subsection["optional"] else "subsection"
    badge = '<span class="optional-badge">Optional</span>' if subsection["optional"] else ""
    items = "".join(render_knowledge_point(item) for item in subsection["items"])
    return f"""
<section class="{classes}" id="{e(subsection['id'])}" data-title="{e(subsection['title'].casefold())}">
  <h4>{badge}<span>{e(subsection['title'])}</span></h4>
  {items}
</section>"""


def render_section(section: dict, initially_expanded: bool) -> str:
    content = []
    for node in section["content"]:
        if node["type"] == "knowledge_point":
            content.append(render_knowledge_point(node))
        else:
            content.append(render_subsection(node))
    expanded = "true" if initially_expanded else "false"
    hidden = "" if initially_expanded else " hidden"
    return f"""
<section class="course-section" id="{e(section['id'])}" data-title="{e(section['title'].casefold())}">
  <header class="section-header">
    <h3>
      <button class="collapse-toggle section-toggle" type="button" aria-expanded="{expanded}" aria-controls="{e(section['id'])}-content">
        <span class="disclosure-icon" aria-hidden="true"></span>
        <span>{e(section['title'])}</span>
      </button>
    </h3>
  </header>
  <div class="collapsible-content section-content" id="{e(section['id'])}-content"{hidden}>
    {''.join(content)}
  </div>
</section>"""


def render_summary(summary: dict, heading_level: int) -> str:
    list_items = "".join(f"<li>{e(item)}</li>" for item in summary["items"])
    groups = []
    group_heading_level = min(heading_level + 1, 6)
    for group in summary["groups"]:
        group_items = "".join(f"<li>{e(item)}</li>" for item in group["items"])
        ordered = bool(group["items"] and re.match(r"^\d+\. ", group["items"][0]))
        tag = "ol" if ordered else "ul"
        if ordered:
            rendered_items = "".join(
                f"<li>{e(re.sub(r'^\\d+\\. ', '', item))}</li>" for item in group["items"]
            )
        else:
            rendered_items = group_items
        groups.append(
            f"<h{group_heading_level}>{e(group['title'])}</h{group_heading_level}>"
            f'<{tag}>{rendered_items}</{tag}>'
        )
    return f"""
<section class="academic-summary" id="{e(summary['id'])}">
  <h{heading_level}>{e(summary['title'])}</h{heading_level}>
  <ul class="summary-stats">{list_items}</ul>
  {''.join(groups)}
</section>"""


def unit_item_count(unit: dict) -> int:
    count = 0
    for section in unit["sections"]:
        for node in section["content"]:
            count += 1 if node["type"] == "knowledge_point" else len(node["items"])
    return count


def render_unit(unit: dict, unit_position: int) -> str:
    expanded = unit_position == 1
    expanded_text = "true" if expanded else "false"
    hidden = "" if expanded else " hidden"
    sections = "".join(
        render_section(section, expanded and section_position == 1)
        for section_position, section in enumerate(unit["sections"], 1)
    )
    total = unit_item_count(unit)
    return f"""
<section class="unit" id="{e(unit['id'])}" data-unit-id="{e(unit['id'])}" data-title="{e(unit['title'].casefold())}">
  <header class="unit-header">
    <h2>
      <button class="collapse-toggle unit-toggle" type="button" aria-expanded="{expanded_text}" aria-controls="{e(unit['id'])}-content">
        <span class="disclosure-icon" aria-hidden="true"></span>
        <span>{e(unit['title'])}</span>
      </button>
    </h2>
    <div class="unit-progress" aria-live="polite">
      <span class="unit-progress-text">0 of {total} complete (0%)</span>
      <span class="mini-progress" aria-hidden="true"><span></span></span>
    </div>
  </header>
  <div class="collapsible-content unit-content" id="{e(unit['id'])}-content"{hidden}>
    {sections}
    {render_summary(unit['summary'], 3)}
  </div>
</section>"""


def render_index(data: dict) -> str:
    title = data["metadata"]["title"]
    intro_items = "".join(f"<li>{e(item)}</li>" for item in data["introduction"]["items"])
    units = "".join(render_unit(unit, position) for position, unit in enumerate(data["units"], 1))
    full_summary = render_summary(data["full_course_summary"], 2)
    navigation = render_navigation(data)
    total = data["metadata"]["counts"]["total_knowledge_points"]
    document = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Interactive full-course Knowledge Point Checklist for Hebden Chemistry 11.">
  <title>{e(title)}</title>
  <link rel="stylesheet" href="styles.css">
  <script>
    window.MathJax = {{
      tex: {{
        inlineMath: [['\\\\(', '\\\\)'], ['$', '$']],
        displayMath: [['\\\\[', '\\\\]'], ['$$', '$$']],
        processEscapes: true
      }},
      options: {{
        skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
      }}
    }};
  </script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
  <script defer src="app.js"></script>
</head>
<body id="top">
  <a class="skip-link" href="#course-content">Skip to checklist</a>
  <header class="site-header">
    <div class="header-inner">
      <p class="eyebrow">Interactive study checklist</p>
      <h1>{e(title)}</h1>
      <p class="course-meta">10 Units · 87 core sections · {total} Knowledge Points</p>
      <div class="overall-progress" aria-live="polite">
        <div class="progress-copy">
          <strong id="overall-progress-text">0 of {total} complete (0%)</strong>
          <span>Progress includes core and optional Knowledge Points.</span>
        </div>
        <div class="progress-track" id="overall-progress-bar" role="progressbar" aria-label="Overall course progress" aria-valuemin="0" aria-valuemax="{total}" aria-valuenow="0">
          <span></span>
        </div>
      </div>
    </div>
  </header>

  <div class="toolbar" aria-label="Checklist controls">
    <div class="toolbar-inner">
      <button class="nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="course-navigation">Course map</button>
      <div class="search-wrap">
        <label for="search-input">Search checklist</label>
        <div class="search-field">
          <input id="search-input" type="search" placeholder="Search titles, formulas, or applications" autocomplete="off">
          <button id="clear-search" class="text-button" type="button">Clear</button>
        </div>
        <span id="search-status" class="search-status" role="status" aria-live="polite"></span>
      </div>
      <div class="toolbar-actions">
        <button id="expand-all" type="button">Expand All</button>
        <button id="collapse-all" type="button">Collapse All</button>
        <button id="reset-progress" class="danger-button" type="button">Reset Progress</button>
      </div>
    </div>
  </div>

  <div class="page-shell">
    <aside class="course-navigation" id="course-navigation" aria-label="Course navigation">
      <div class="nav-sticky">
        <p class="nav-heading">Course map</p>
        <nav>
          <ul class="unit-nav">{navigation}</ul>
          <a class="full-summary-link" href="#full-course-summary">Full Course Summary</a>
        </nav>
      </div>
    </aside>

    <main id="course-content">
      <section class="how-to-use" id="how-to-use-this-checklist">
        <h2>{e(data['introduction']['title'])}</h2>
        <ul>{intro_items}</ul>
      </section>
      <p id="no-results" class="no-results" hidden>No matching checklist content was found.</p>
      <div id="units-container">{units}</div>
      {full_summary}
    </main>
  </div>

  <a class="back-to-top" id="back-to-top" href="#top">Back to Top</a>

  <footer class="site-footer">
    <p>Progress is stored only in this browser on this device. Formula rendering requires internet access for MathJax.</p>
  </footer>
</body>
</html>
"""
    return "\n".join(line.rstrip() for line in document.splitlines()) + "\n"


def build_outputs() -> tuple[str, str]:
    data = parse_source()
    json_output = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    html_output = render_index(data)
    return html_output, json_output


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="verify generated files are current")
    args = parser.parse_args()
    html_output, json_output = build_outputs()

    if args.check:
        failures = []
        for path, expected in ((INDEX_PATH, html_output), (DATA_PATH, json_output)):
            actual = path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else None
            if actual != expected:
                failures.append(str(path.relative_to(ROOT)))
        if failures:
            print("Generated files are stale: " + ", ".join(failures), file=sys.stderr)
            return 1
        print("PASS: index.html and data/checklist.json exactly match the locked Markdown generator output.")
        return 0

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text(html_output, encoding="utf-8", newline="\n")
    DATA_PATH.write_text(json_output, encoding="utf-8", newline="\n")
    print("Generated index.html and data/checklist.json from source_markdown.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
