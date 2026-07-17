# Codex Handoff Document

## 1. Project Identity

- **Project title:** Hebden Chemistry 11 — Full Course Knowledge Point Checklist
- **Textbook:** *Hebden: Chemistry 11 — A Workbook for Students*
- **Subject and course level:** Secondary-school Chemistry 11
- **Current version:** Academic master v1; interactive static site v1
- **Handoff date:** 2026-07-17
- **Course structure:** 10 Units and no separate Chapters

### Verified academic baseline

- Total Units: 10
- Total Chapters: 0 — this textbook does not use chapters
- Total Core Sections: 87
- Total Core Knowledge Points: 504
- Optional Extension / Investigation Sections: 4
- Optional Extension / Investigation Knowledge Points: 20
- Total Checklist Items Including Optional Content: 524

## 2. Source Files

### Academic source files

- `source_markdown.md` — authoritative academic source of truth
- `source_docx.docx` — polished student-facing reference document

### Interactive HTML status

Interactive static site v1 has been created from `source_markdown.md` on branch `codex/interactive-site-v1`. The committed HTML and JSON are deterministic outputs of `scripts/generate_site.py`; the student-facing site has no runtime build or JSON-fetch dependency.

### Source integrity

- `source_markdown.md` SHA-256: `0120d94d21725f9cc394bf8dee5e0e084da496d3bbd6d3df75206eaaf0999466`
- `source_docx.docx` SHA-256: `d9cb5cb28da49bccac07e4423712eba50486bdc1cf7d6d8b035488e86087aa43`

The package copies match the finalized source files byte-for-byte.

## 3. Academic Content Lock Rules

These rules are non-negotiable:

1. Academic checklist content is locked.
2. Do not rewrite, summarize, remove, merge, or reorder any Knowledge Point.
3. Do not remove any Unit, numbered section, named subsection, Optional Extension, Optional Investigation, Unit Summary, or Full Course Summary.
4. Do not invent Chapter headings because this textbook does not use chapters.
5. Do not change textbook page ranges.
6. Do not change formulas or chemical notation unless explicitly instructed to repair a formatting bug.
7. Engineering changes must preserve academic meaning exactly.
8. If content appears inconsistent, flag it instead of silently editing it.
9. `source_markdown.md` is the academic source of truth.
10. Preserve Knowledge Point order and section order exactly.
11. Preserve chemical formulas, charges, subscripts, phase symbols, reaction arrows, and LaTeX delimiters.
12. The trailing `Next Step Prompt` in the source Markdown is workflow metadata, not academic checklist content. Keep the source file unchanged, but omit that workflow metadata from the student-facing website.

## 4. Interactive Site v1 Features

The first complete site version includes:

- MathJax formula rendering
- Stable Unit navigation
- Stable numbered-section and subsection navigation
- Clickable KP checkboxes
- Overall progress tracking
- Per-Unit progress tracking
- `localStorage` saving
- Reset Progress with confirmation
- Search across Unit titles, section titles, subsection titles, KP titles, Core idea/formula lines, and Key application lines
- Collapsible Units and sections
- Expand All
- Collapse All
- Back to Top
- Mobile-responsive layout
- Print-friendly formatting
- GitHub Pages compatibility

## 5. Engineering Structure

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

`data/checklist.json` and semantic `index.html` are generated together from the locked Markdown. The generator asserts the academic baseline and stable IDs, and `--check` proves both committed files are current. The HTML contains the complete checklist so direct local opening does not depend on `fetch()`.

## 6. Testing Requirements

### Academic content preservation

- [ ] All 10 Units are present.
- [ ] All 87 core sections are present.
- [ ] All 504 core KPs are present.
- [ ] All 4 optional sections are present.
- [ ] All 20 optional KPs are present.
- [ ] All 524 checklist items are represented.
- [ ] All Unit Summaries are present.
- [ ] The Full Course Summary is present.
- [ ] No academic wording was changed.
- [ ] No Chapter headings were invented.
- [ ] Page ranges, formulas, and chemical notation are preserved.

### Formula rendering

- [ ] MathJax supports inline and display formulas.
- [ ] Raw LaTeX remains readable if MathJax fails.
- [ ] Formula escaping remains intact after any JSON or HTML conversion.

### Navigation and interaction

- [ ] Navigation anchors are unique and stable.
- [ ] Sticky navigation does not cover target headings.
- [ ] Checkboxes and progress update immediately.
- [ ] `localStorage` persists progress after refresh.
- [ ] Reset Progress works with confirmation.
- [ ] Search does not erase progress.
- [ ] Search keeps matching parent Units and sections visible.
- [ ] Collapse and expand actions preserve checkbox state.
- [ ] Expand All and Collapse All work.
- [ ] Back to Top works.

### Runtime and deployment

- [ ] The site works locally without a backend or build step.
- [ ] The browser console has no errors.
- [ ] All CSS, JavaScript, and data paths are relative.
- [ ] The site is ready for GitHub Pages.

## 7. Deployment Target

- **Platform:** GitHub Pages
- **Repository name:** `Chemistry11-checklist`
- **Branch:** `main`
- **Published folder:** repository root
- **URL format:** `https://GITHUB_USERNAME.github.io/Chemistry11-checklist/`

The GitHub username is selected at deployment time; all other deployment values are fixed above.

## 8. Known Risks

- MathJax requires internet access.
- `localStorage` progress is browser- and device-specific.
- Moving content into JSON may damage LaTeX escaping.
- Refactoring may break anchor IDs.
- Search may hide parent sections incorrectly.
- Sticky navigation may cover headings.
- Automated content conversion may alter chemical subscripts, charges, or reaction arrows.
- Duplicate KP numbers across different sections require stable IDs based on Unit, section, and item position rather than KP number alone.
- The source Markdown contains workflow metadata after `## Next Step Prompt`; it must not appear in the student-facing site.
- Optional-item progress policy must be explicit and consistently implemented.

## 9. Next Engineering Milestone

After Pull Request review and merge, enable GitHub Pages from `main` at `/root`, run production regression QA, and then continue with the remaining items in `FEATURE_BACKLOG.md`. Academic changes remain outside the engineering scope unless separately authorized.
