# Hebden Chemistry 11 — Interactive Knowledge Point Checklist

This repository provides a student-facing, interactive checklist for *Hebden: Chemistry 11 — A Workbook for Students*. It covers the full course without inventing Chapter headings: 10 Units, 87 core sections, 504 core Knowledge Points, 4 optional sections, and 20 optional Knowledge Points.

## Academic source of truth

`source_markdown.md` is the authoritative academic source. `source_docx.docx` is a polished reference copy and visual cross-check.

Academic content is locked. Engineering work must not rewrite, summarize, remove, merge, reorder, or relabel any Unit, numbered section, named subsection, optional section, Knowledge Point, Unit Summary, or Full Course Summary. Textbook page ranges, LaTeX delimiters, chemical formulas, charges, subscripts, phase symbols, and reaction arrows must remain unchanged. The textbook has no Chapters, so the site must not add Chapter headings.

The trailing `Next Step Prompt` in `source_markdown.md` is workflow metadata. It remains in the source file but is intentionally omitted from the student-facing site.

## Repository structure

- `index.html` — generated semantic site content and MathJax configuration
- `styles.css` — responsive, accessible, and print-specific presentation
- `app.js` — checkbox state, progress, search, collapse controls, and navigation behaviour
- `data/checklist.json` — lossless structured representation generated from the locked Markdown
- `scripts/generate_site.py` — deterministic development-only Markdown-to-HTML/JSON generator
- `scripts/qa_static_site.py` — structural, count, identifier, source-hash, path, and feature QA
- `404.html` — GitHub Pages not-found page
- `DEPLOY_TO_GITHUB_PAGES.md` — repository-specific deployment instructions
- `CODEX_QA_CHECKLIST.md` — release and regression checklist
- `FEATURE_BACKLOG.md` — post-v1 feature backlog and implementation status
- `CODEX_HANDOFF.md` and `README_FOR_CODEX.md` — project history and engineering handoff context
- `source_markdown.md` and `source_docx.docx` — locked academic source files
- `.nojekyll` — prevents Jekyll processing on GitHub Pages

The committed `index.html` contains the complete checklist, so the site works without fetching JSON and can be opened directly from the filesystem. The JSON file supports auditing and future maintenance without becoming a runtime dependency.

## Interactive features

- MathJax rendering for `\(...\)`, `$...$`, `\[...\]`, and `$$...$$`
- stable Unit, numbered-section, and subsection anchors
- exactly 524 structurally identified checkboxes
- overall and per-Unit progress, including optional content
- immediate progress updates and `localStorage` persistence
- confirmed Reset Progress action
- search across Unit, section, subsection, KP, Core idea/formula, and Key application text
- collapsible Units and numbered sections
- Expand All, Collapse All, and Back to Top controls
- keyboard focus indicators, reduced-motion support, and mobile layouts down to 320 px
- print styles that remove navigation and controls while expanding course content
- relative asset paths compatible with GitHub Pages project sites

## Local testing

No backend, package install, external CSS framework, or build step is required. Open `index.html` directly in a modern browser.

For consistent local HTTP behaviour, run this command from the repository root:

```bash
python -m http.server 8000
```

Then open [http://localhost:8000/](http://localhost:8000/).

MathJax is loaded from a CDN, so formula typesetting requires internet access. If the CDN is unavailable, the raw LaTeX remains present and readable in the HTML.

## Progress storage

Checkbox state is saved under a versioned `localStorage` key. Progress is limited to the current browser, device, and site origin. Private browsing may not retain it; clearing browser data removes it; and a different deployed origin has separate storage. Search, navigation, and collapse actions do not change saved progress.

Core and optional Knowledge Points both count toward the displayed v1 progress totals.

## QA

Run the deterministic generator check and static QA from the repository root:

```bash
python scripts/generate_site.py --check
python scripts/qa_static_site.py
node --check app.js
```

Then run every applicable manual and browser check in `CODEX_QA_CHECKLIST.md`, including checkbox interaction, refresh persistence, reset confirmation, search behaviour, expand/collapse, 320 px layout, print preview, internal navigation, and console errors.

If the academic source is deliberately revised in a future content-controlled release, regenerate the derived files with:

```bash
python scripts/generate_site.py
```

Do not regenerate after an unreviewed academic edit.

## GitHub Pages target

- Repository: `Chemistry11-checklist`
- Publishing branch: `main`
- Publishing folder: `/root`
- Expected URL: `https://GITHUB_USERNAME.github.io/Chemistry11-checklist/`

See `DEPLOY_TO_GITHUB_PAGES.md` for the exact setup steps.
