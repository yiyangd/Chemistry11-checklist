# Codex Engineering QA Checklist

**Project:** Hebden Chemistry 11 — Full Course Knowledge Point Checklist  
**QA version:** 1.0  
**Academic source of truth:** `source_markdown.md`

Run this checklist after initial site creation, every refactor, every bug fix, every feature addition, and before deployment.

## 1. Source Baseline

- [ ] `source_markdown.md` exists and is unchanged.
- [ ] `source_docx.docx` exists and opens.
- [ ] The Markdown contains 10 Units.
- [ ] The Markdown contains 87 core sections.
- [ ] The Markdown contains 504 core KPs.
- [ ] The Markdown contains 4 optional sections.
- [ ] The Markdown contains 20 optional KPs.
- [ ] The Markdown contains 524 total checklist items.
- [ ] The textbook is represented without invented Chapter headings.

## 2. Content Preservation

- [ ] All Units are present and in source order.
- [ ] All numbered sections are present and in source order.
- [ ] All named subsections are present and in source order.
- [ ] All Knowledge Points are present and in source order.
- [ ] All Optional Extensions and Optional Investigations are present.
- [ ] All Unit Summaries are present.
- [ ] The Full Course Summary is present.
- [ ] Academic wording was not rewritten.
- [ ] Academic wording was not summarized.
- [ ] Academic content was not removed, merged, or reordered.
- [ ] Textbook page ranges are preserved.
- [ ] Chemical formulas, charges, subscripts, phase symbols, and arrows are preserved.
- [ ] The workflow-only `Next Step Prompt` is omitted from the student-facing site.

## 3. Stable Identifiers and Navigation

- [ ] Every Unit has a unique stable anchor ID.
- [ ] Every numbered section has a unique stable anchor ID.
- [ ] Every named subsection has a unique stable anchor ID.
- [ ] Every checkbox has a unique ID based on structural position, not KP number alone.
- [ ] Unit navigation links work.
- [ ] Section navigation links work.
- [ ] Smooth scrolling works when enabled.
- [ ] Sticky navigation does not cover target headings.
- [ ] Back to Top works.
- [ ] No duplicate IDs exist.

## 4. MathJax and Formula Safety

- [ ] MathJax CDN is included.
- [ ] MathJax configuration supports `\(...\)`.
- [ ] MathJax configuration supports `$...$`.
- [ ] MathJax configuration supports `\[...\]`.
- [ ] MathJax configuration supports `$$...$$`.
- [ ] Inline formulas render correctly.
- [ ] Display formulas render correctly.
- [ ] Raw LaTeX remains readable if the CDN fails.
- [ ] JSON or JavaScript escaping does not damage backslashes.
- [ ] Search and collapse operations do not break rendered formulas.

## 5. Checkboxes and Progress

- [ ] Every one of the 524 KPs has a clickable checkbox.
- [ ] Checking a box updates progress immediately.
- [ ] Unchecking a box updates progress immediately.
- [ ] Overall progress is correct.
- [ ] Per-Unit progress is correct.
- [ ] The optional-item inclusion policy is explicit.
- [ ] Progress denominators follow the selected policy.
- [ ] Checkbox states are saved to `localStorage`.
- [ ] Progress persists after refresh.
- [ ] Reset Progress asks for confirmation.
- [ ] Reset Progress clears the intended states only.
- [ ] Search, collapse, theme, and print actions do not erase progress.

## 6. Search

- [ ] Search matches Unit titles.
- [ ] Search matches numbered section titles.
- [ ] Search matches subsection titles.
- [ ] Search matches KP titles.
- [ ] Search matches Core idea/formula lines.
- [ ] Search matches Key application lines.
- [ ] Matching parent Units and sections remain visible.
- [ ] Clearing search restores the complete document.
- [ ] Search does not erase checkbox states.
- [ ] Search does not break MathJax.

## 7. Expand and Collapse

- [ ] Units can expand and collapse.
- [ ] Sections can expand and collapse.
- [ ] Expand All works.
- [ ] Collapse All works.
- [ ] Collapse state does not change checkbox state.
- [ ] Search results remain understandable when content was previously collapsed.
- [ ] Clearing search restores the intended expand/collapse state.

## 8. Responsive and Visual Layout

- [ ] Desktop layout is readable.
- [ ] Tablet layout is readable.
- [ ] Phone layout is readable at 320 px width.
- [ ] No unintended horizontal page overflow occurs.
- [ ] Controls are large enough to tap.
- [ ] KP cards are easy to scan.
- [ ] Optional content is distinct but not distracting.
- [ ] Long formulas and chemical names wrap safely.
- [ ] Focus indicators are visible for keyboard users.
- [ ] Colour contrast is acceptable.

## 9. Print QA

- [ ] Print styles remove navigation and interactive controls.
- [ ] Unit and section headings remain visible.
- [ ] Page ranges remain visible.
- [ ] Formulas remain readable.
- [ ] Checkbox state is recognizable in print.
- [ ] Content is not clipped at page boundaries.
- [ ] Empty decorative pages are not produced.

## 10. Local Runtime and Browser QA

- [ ] Site opens locally by opening `index.html`, or a documented static-server command is provided.
- [ ] No backend is required.
- [ ] No build step is required.
- [ ] No external CSS framework is required.
- [ ] CSS paths are relative and correct.
- [ ] JavaScript paths are relative and correct.
- [ ] Data paths are relative and correct.
- [ ] Browser console has no errors.
- [ ] No broken links are present.
- [ ] Initial page load has no major performance issue.

## 11. GitHub Pages Readiness

- [ ] `index.html` exists in the repository root.
- [ ] `.nojekyll` exists in the repository root.
- [ ] `README.md` exists.
- [ ] `DEPLOY_TO_GITHUB_PAGES.md` exists.
- [ ] `404.html` exists and links back to the home page.
- [ ] Site paths work under a project subdirectory.
- [ ] No absolute localhost paths are used.
- [ ] The site works at the GitHub Pages repository URL.
- [ ] MathJax internet dependency is documented.
- [ ] `localStorage` browser/device scope is documented.

## 12. Release Recommendation

Select one:

- [ ] Ready for deployment
- [ ] Needs minor engineering fixes
- [ ] Needs major regression repair
- [ ] Needs content-side review before further engineering

### QA Notes

- Issues found:
- Fixes applied:
- Remaining risks:
- Tested browser(s):
- Tested viewport(s):
- Release version:
- QA date:
