# README for Codex

## Project Purpose

This repository contains the completed academic content and the first maintainable interactive static-site version of **Hebden Chemistry 11 — Full Course Knowledge Point Checklist**.

The intended product is a student-facing interactive checklist with formula rendering, navigation, progress tracking, search, collapsible content, and persistent checkbox states.

## Academic Source of Truth

`source_markdown.md` is the authoritative academic source.

Verified baseline:

- 10 Units
- 0 Chapters — the textbook does not use chapters
- 87 core sections
- 504 core Knowledge Points
- 4 optional sections
- 20 optional Knowledge Points
- 524 total checklist items

`source_docx.docx` is a polished reference copy and visual cross-check, not the preferred source for automated site generation.

## Academic Content Lock

Do not rewrite, summarize, remove, merge, or reorder academic checklist content. Preserve:

- Unit order
- numbered sections and named subsections
- Knowledge Point order and wording
- textbook page ranges
- optional labels
- Unit Summaries
- Full Course Summary
- formulas and chemical notation

Do not invent Chapter headings. When a possible content issue is found, report it rather than editing it silently.

The trailing `Next Step Prompt` in `source_markdown.md` is workflow metadata. Leave the source file unchanged, but do not render that metadata in the student-facing website.

## Current Project Status

Completed:

- Textbook structure audit
- Unit production plan
- Unit-by-Unit Knowledge Point extraction
- Unit Markdown normalization
- Ten Unit DOCX files
- Full-course audit
- Full-course master Markdown
- Full-course master DOCX
- Codex handoff package
- Interactive semantic HTML and lossless JSON data
- Stable structural identifiers and course navigation
- Checkbox progress, per-Unit progress, `localStorage`, reset, search, and collapse controls
- MathJax, responsive, print, 404, and GitHub Pages packaging
- Deterministic static QA and browser regression QA

Not yet completed:

- Pull Request review and merge into `main`
- GitHub Pages enablement from `main` and `/root`
- Production URL regression QA

## Recommended Next Engineering Step

Review and merge the interactive-site v1 Pull Request, enable GitHub Pages, and run the production regression pass while preserving every academic item exactly.

Current structure:

```text
Chemistry11-checklist/
  index.html
  styles.css
  app.js
  data/
    checklist.json
  README.md
  DEPLOY_TO_GITHUB_PAGES.md
  FEATURE_BACKLOG.md
  CODEX_QA_CHECKLIST.md
  README_FOR_CODEX.md
  CODEX_HANDOFF.md
  source_markdown.md
  source_docx.docx
  scripts/
    generate_site.py
    qa_static_site.py
  .nojekyll
  404.html
```

`data/checklist.json` and `index.html` are deterministic outputs of the locked Markdown. The generator asserts all academic counts, formula strings, order, and stable identifiers before writing either file.

## Required Site Features

- MathJax formula rendering
- stable Unit and section navigation
- clickable checkboxes for all 524 checklist items
- overall progress
- per-Unit progress
- `localStorage` persistence
- Reset Progress with confirmation
- search across headings and all KP text
- collapsible Units and sections
- Expand All and Collapse All
- Back to Top
- mobile-responsive layout
- print-friendly formatting
- GitHub Pages compatibility

## Local Testing Procedure

After creating the site:

1. Confirm all required site files exist.
2. Open `index.html` directly in a modern browser.
3. When browser security restrictions affect data loading, run a local static server from the site folder:

```bash
python -m http.server 8000
```

4. Open `http://localhost:8000/`.
5. Run every item in `CODEX_QA_CHECKLIST.md`.
6. Confirm there are no browser-console errors.
7. Compare item counts and representative formulas against `source_markdown.md`.

The final deployed site must not require a backend or build step.

## GitHub Pages Target

- Repository: `Chemistry11-checklist`
- Branch: `main`
- Published folder: repository root
- URL format: `https://GITHUB_USERNAME.github.io/Chemistry11-checklist/`

The GitHub username is supplied during deployment.

## MathJax Requirement

MathJax may be loaded from its CDN. Formula rendering therefore requires internet access. The raw LaTeX source must remain readable when MathJax is unavailable.

## localStorage Behaviour

Checkbox states, progress settings, theme preferences, and other local study settings may be stored in `localStorage`.

Important limits:

- data is stored per browser and per device;
- private/incognito sessions may not retain data;
- clearing browser storage removes saved progress;
- deployment to a different origin creates a separate storage area;
- export/import is a future backlog feature, not a baseline assumption.

## Package Files

- `source_markdown.md`
- `source_docx.docx`
- `CODEX_HANDOFF.md`
- `FEATURE_BACKLOG.md`
- `CODEX_QA_CHECKLIST.md`
- `README_FOR_CODEX.md`
- `.nojekyll`

## First Release Gate

Do not call the site complete until:

- all 524 KPs are present;
- all formulas and page ranges are preserved;
- no academic wording has changed;
- navigation, search, checkboxes, progress, reset, collapse, and persistence pass QA;
- mobile and print layouts are readable;
- the console has no errors;
- the repository is GitHub Pages-ready.
