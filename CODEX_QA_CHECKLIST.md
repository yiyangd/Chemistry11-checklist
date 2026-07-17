# Codex Engineering QA Checklist

**Project:** Hebden Chemistry 11 — Full Course Knowledge Point Checklist  
**QA version:** 1.0  
**Academic source of truth:** `source_markdown.md`

Run this checklist after initial site creation, every refactor, every bug fix, every feature addition, and before deployment.

## 1. Source Baseline

- [x] `source_markdown.md` exists and is unchanged.
- [x] `source_docx.docx` exists and opens structurally as valid OOXML.
- [x] The Markdown contains 10 Units.
- [x] The Markdown contains 87 core sections.
- [x] The Markdown contains 504 core KPs.
- [x] The Markdown contains 4 optional sections.
- [x] The Markdown contains 20 optional KPs.
- [x] The Markdown contains 524 total checklist items.
- [x] The textbook is represented without invented Chapter headings.

## 2. Content Preservation

- [x] All Units are present and in source order.
- [x] All numbered sections are present and in source order.
- [x] All named subsections are present and in source order.
- [x] All Knowledge Points are present and in source order.
- [x] All Optional Extensions and Optional Investigations are present.
- [x] All Unit Summaries are present.
- [x] The Full Course Summary is present.
- [x] Academic wording was not rewritten.
- [x] Academic wording was not summarized.
- [x] Academic content was not removed, merged, or reordered.
- [x] Textbook page ranges are preserved.
- [x] Chemical formulas, charges, subscripts, phase symbols, and arrows are preserved.
- [x] The workflow-only `Next Step Prompt` is omitted from the student-facing site.

## 3. Stable Identifiers and Navigation

- [x] Every Unit has a unique stable anchor ID.
- [x] Every numbered section has a unique stable anchor ID.
- [x] Every named subsection has a unique stable anchor ID.
- [x] Every checkbox has a unique ID based on structural position, not KP number alone.
- [x] Unit navigation links work.
- [x] Section navigation links work.
- [x] Smooth scrolling works when enabled.
- [x] Sticky navigation does not cover target headings.
- [x] Back to Top works.
- [x] No duplicate IDs exist.

## 4. MathJax and Formula Safety

- [x] MathJax CDN is included.
- [x] MathJax configuration supports `\(...\)`.
- [x] MathJax configuration supports `$...$`.
- [x] MathJax configuration supports `\[...\]`.
- [x] MathJax configuration supports `$$...$$`.
- [x] Inline formulas render correctly.
- [x] Display formulas render correctly.
- [x] Raw LaTeX remains readable if the CDN fails.
- [x] JSON or JavaScript escaping does not damage backslashes.
- [x] Search and collapse operations do not break rendered formulas.

## 5. Checkboxes and Progress

- [x] Every one of the 524 KPs has a clickable checkbox.
- [x] Checking a box updates progress immediately.
- [x] Unchecking a box updates progress immediately.
- [x] Overall progress is correct.
- [x] Per-Unit progress is correct.
- [x] The optional-item inclusion policy is explicit.
- [x] Progress denominators follow the selected policy.
- [x] Checkbox states are saved to `localStorage`.
- [x] Progress persists after refresh.
- [x] Reset Progress asks for confirmation.
- [x] Reset Progress clears the intended states only.
- [x] Search, collapse, theme, and print actions do not erase progress.

## 6. Search

- [x] Search matches Unit titles.
- [x] Search matches numbered section titles.
- [x] Search matches subsection titles.
- [x] Search matches KP titles.
- [x] Search matches Core idea/formula lines.
- [x] Search matches Key application lines.
- [x] Matching parent Units and sections remain visible.
- [x] Clearing search restores the complete document.
- [x] Search does not erase checkbox states.
- [x] Search does not break MathJax.

## 7. Expand and Collapse

- [x] Units can expand and collapse.
- [x] Sections can expand and collapse.
- [x] Expand All works.
- [x] Collapse All works.
- [x] Collapse state does not change checkbox state.
- [x] Search results remain understandable when content was previously collapsed.
- [x] Clearing search restores the intended expand/collapse state.

## 8. Responsive and Visual Layout

- [x] Desktop layout is readable.
- [x] Tablet layout is readable.
- [x] Phone layout is readable at 320 px width.
- [x] No unintended horizontal page overflow occurs.
- [x] Controls are large enough to tap.
- [x] KP cards are easy to scan.
- [x] Optional content is distinct but not distracting.
- [x] Long formulas and chemical names wrap or scroll safely.
- [x] Focus indicators are visible for keyboard users.
- [x] Colour contrast is acceptable.

## 9. Print QA

- [x] Print styles remove navigation and interactive controls.
- [x] Unit and section headings remain visible.
- [x] Page ranges remain visible.
- [x] Formulas remain readable.
- [x] Checkbox state is recognizable in print.
- [ ] Content is not clipped at page boundaries.
- [ ] Empty decorative pages are not produced.

## 10. Local Runtime and Browser QA

- [x] Site opens locally by opening `index.html`, or a documented static-server command is provided.
- [x] No backend is required.
- [x] No build step is required.
- [x] No external CSS framework is required.
- [x] CSS paths are relative and correct.
- [x] JavaScript paths are relative and correct.
- [x] Data paths are relative and correct.
- [x] Browser console has no errors.
- [x] No broken links are present.
- [x] Initial page load has no major performance issue.

## 11. GitHub Pages Readiness

- [x] `index.html` exists in the repository root.
- [x] `.nojekyll` exists in the repository root.
- [x] `README.md` exists.
- [x] `DEPLOY_TO_GITHUB_PAGES.md` exists.
- [x] `404.html` exists and links back to the home page.
- [x] Site paths work under a project subdirectory.
- [x] No absolute localhost paths are used.
- [ ] The site works at the GitHub Pages repository URL.
- [x] MathJax internet dependency is documented.
- [x] `localStorage` browser/device scope is documented.

## 12. Release Recommendation

Select one:

- [x] Ready for deployment
- [ ] Needs minor engineering fixes
- [ ] Needs major regression repair
- [ ] Needs content-side review before further engineering

### QA Notes

- Issues found: the first static QA revision counted the Full Course Summary as a Unit Summary; MathJax inline output caused horizontal overflow at 320 px; the stacked mobile toolbar could cover anchor targets; direct anchor refreshes shifted after MathJax layout; Back to Top relied on inconsistent native fragment scrolling.
- Fixes applied: corrected the QA counter; constrained MathJax containers; made the phone toolbar non-sticky; enlarged checkbox label tap targets; reduced the initial expansion to one section; restored anchors after load and MathJax startup; added explicit Back to Top scrolling.
- Remaining risks: production GitHub Pages has not been enabled; OS print preview/Save as PDF was not available in the in-app browser, so clipping and empty-page checks remain open; direct `file:` navigation was blocked by the browser QA security policy, although the site has no runtime fetch dependency and the documented local HTTP workflow passed.
- Tested browser(s): Codex in-app browser (Chromium-based), plus deterministic Python and Node static checks.
- Tested viewport(s): 1280 × 800 and 320 × 800; default desktop viewport visual review.
- Release version: interactive static site v1.
- QA date: 2026-07-17.
