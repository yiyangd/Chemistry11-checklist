#!/usr/bin/env python3
"""Run deterministic structural QA for the generated static checklist site."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

import generate_site


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SOURCE_HASH = "0120d94d21725f9cc394bf8dee5e0e084da496d3bbd6d3df75206eaaf0999466"
EXPECTED_DOCX_HASH = "d9cb5cb28da49bccac07e4423712eba50486bdc1cf7d6d8b035488e86087aa43"
REQUIRED_FILES = [
    "index.html",
    "styles.css",
    "app.js",
    "data/checklist.json",
    "README.md",
    "DEPLOY_TO_GITHUB_PAGES.md",
    "FEATURE_BACKLOG.md",
    "CODEX_QA_CHECKLIST.md",
    "README_FOR_CODEX.md",
    "CODEX_HANDOFF.md",
    "source_markdown.md",
    "source_docx.docx",
    ".nojekyll",
    "404.html",
]


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.href_fragments: list[str] = []
        self.checkbox_ids: list[str] = []
        self.units = 0
        self.course_sections = 0
        self.core_subsections = 0
        self.optional_sections = 0
        self.unit_summaries = 0
        self.full_course_summary = 0
        self.stylesheet_paths: list[str] = []
        self.script_paths: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        element_id = attributes.get("id")
        if element_id:
            self.ids.append(element_id)
        href = attributes.get("href")
        if href and href.startswith("#"):
            self.href_fragments.append(href[1:])
        classes = set((attributes.get("class") or "").split())
        if "unit" in classes:
            self.units += 1
        if "course-section" in classes:
            self.course_sections += 1
        if "subsection" in classes:
            if "optional-section" in classes:
                self.optional_sections += 1
            else:
                self.core_subsections += 1
        if (
            "academic-summary" in classes
            and element_id
            and element_id.endswith("-summary")
            and element_id != "full-course-summary"
        ):
            self.unit_summaries += 1
        if element_id == "full-course-summary":
            self.full_course_summary += 1
        if tag == "input" and attributes.get("type") == "checkbox":
            self.checkbox_ids.append(attributes.get("id") or "")
        if tag == "link" and attributes.get("rel") == "stylesheet" and href:
            self.stylesheet_paths.append(href)
        src = attributes.get("src")
        if tag == "script" and src:
            self.script_paths.append(src)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalized_markdown_hash(path: Path) -> str:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    failures: list[str] = []
    passes: list[str] = []

    missing = [name for name in REQUIRED_FILES if not (ROOT / name).exists()]
    if missing:
        failures.append("Missing required files: " + ", ".join(missing))
    else:
        passes.append(f"All {len(REQUIRED_FILES)} required repository files are present")

    source_hash = normalized_markdown_hash(ROOT / "source_markdown.md")
    docx_hash = sha256(ROOT / "source_docx.docx")
    if source_hash != EXPECTED_SOURCE_HASH:
        failures.append(f"source_markdown.md hash mismatch: {source_hash}")
    else:
        passes.append("source_markdown.md matches the locked SHA-256 after newline normalization")
    if docx_hash != EXPECTED_DOCX_HASH:
        failures.append(f"source_docx.docx hash mismatch: {docx_hash}")
    else:
        passes.append("source_docx.docx matches the locked SHA-256 byte-for-byte")

    expected_html, expected_json = generate_site.build_outputs()
    actual_html = (ROOT / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")
    actual_json_text = (ROOT / "data" / "checklist.json").read_text(encoding="utf-8").replace("\r\n", "\n")
    if actual_html != expected_html or actual_json_text != expected_json:
        failures.append("Generated HTML or JSON does not exactly match the locked Markdown generator output")
    else:
        passes.append("Generated HTML and JSON exactly match deterministic locked-source output")

    data = json.loads(actual_json_text)
    counts = data["metadata"]["counts"]
    if counts != generate_site.EXPECTED:
        failures.append(f"JSON academic counts mismatch: {counts}")
    else:
        passes.append("JSON verifies 10 Units, 87 core sections, 504 core KPs, 4 optional sections, 20 optional KPs, and 524 total KPs")

    parser = SiteParser()
    parser.feed(actual_html)
    duplicate_ids = sorted(value for value, count in Counter(parser.ids).items() if count > 1)
    if duplicate_ids:
        failures.append("Duplicate HTML IDs: " + ", ".join(duplicate_ids[:10]))
    else:
        passes.append(f"All {len(parser.ids)} HTML IDs are unique")

    missing_targets = sorted(set(parser.href_fragments) - set(parser.ids))
    if missing_targets:
        failures.append("Navigation targets are missing: " + ", ".join(missing_targets[:10]))
    else:
        passes.append(f"All {len(parser.href_fragments)} internal navigation links have valid targets")

    if len(parser.checkbox_ids) != 524 or len(set(parser.checkbox_ids)) != 524:
        failures.append(
            f"Expected 524 uniquely identified checkboxes, found {len(parser.checkbox_ids)} total and {len(set(parser.checkbox_ids))} unique"
        )
    else:
        passes.append("Exactly 524 uniquely identified checklist checkboxes are present")

    html_counts = {
        "units": parser.units,
        "core_sections": parser.course_sections + parser.core_subsections,
        "optional_sections": parser.optional_sections,
        "unit_summaries": parser.unit_summaries,
        "full_course_summary": parser.full_course_summary,
    }
    expected_html_counts = {
        "units": 10,
        "core_sections": 87,
        "optional_sections": 4,
        "unit_summaries": 10,
        "full_course_summary": 1,
    }
    if html_counts != expected_html_counts:
        failures.append(f"HTML structure counts mismatch: {html_counts}")
    else:
        passes.append("HTML includes all Units, core sections, optional sections, Unit Summaries, and the Full Course Summary")

    if "Next Step Prompt" in actual_html or "Next Step Prompt" in actual_json_text:
        failures.append("Workflow-only Next Step Prompt leaked into student-facing output")
    else:
        passes.append("Workflow-only Next Step Prompt is omitted from student-facing output")

    for relative_path in parser.stylesheet_paths:
        if relative_path.startswith(("http://", "https://", "/")) or not (ROOT / relative_path).exists():
            failures.append(f"Broken or non-relative stylesheet path: {relative_path}")
    for relative_path in parser.script_paths:
        if relative_path.startswith("https://cdn.jsdelivr.net/"):
            continue
        if relative_path.startswith(("http://", "https://", "/")) or not (ROOT / relative_path).exists():
            failures.append(f"Broken or non-relative script path: {relative_path}")
    if not any("stylesheet path" in failure or "script path" in failure for failure in failures):
        passes.append("Local CSS and JavaScript paths are relative and valid")

    mathjax_tokens = [
        "window.MathJax",
        "['\\\\(', '\\\\)']",
        "['$', '$']",
        "['\\\\[', '\\\\]']",
        "['$$', '$$']",
        "tex-mml-chtml.js",
    ]
    if not all(token in actual_html for token in mathjax_tokens):
        failures.append("MathJax configuration is missing one or more required delimiter forms")
    else:
        passes.append("MathJax CDN configuration supports all four required delimiter forms")

    app_js = (ROOT / "app.js").read_text(encoding="utf-8")
    required_js_tokens = [
        "localStorage",
        "window.confirm",
        "updateProgress",
        "applySearch",
        "expand-all",
        "collapse-all",
        "reset-progress",
    ]
    if not all(token in app_js for token in required_js_tokens):
        failures.append("One or more required interaction implementations are absent from app.js")
    else:
        passes.append("Static interaction audit found persistence, progress, reset, search, and expand/collapse implementations")

    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    if "@media print" not in css or "@media (max-width: 680px)" not in css:
        failures.append("Responsive or print CSS is missing")
    else:
        passes.append("Responsive and print-specific CSS are present")

    if "localhost" in actual_html or "localhost" in app_js or "localhost" in css:
        failures.append("A localhost-only runtime path appears in site assets")
    else:
        passes.append("No localhost-only runtime paths are present")

    for message in passes:
        print(f"PASS: {message}")
    for message in failures:
        print(f"FAIL: {message}", file=sys.stderr)
    print(f"\nStatic QA: {len(passes)} passed, {len(failures)} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
