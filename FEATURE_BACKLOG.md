# Feature Backlog

**Project:** Hebden Chemistry 11 — Full Course Knowledge Point Checklist  
**Backlog version:** 1.0  
**Status date:** 2026-07-17  
**Academic source:** `source_markdown.md`

Academic content is locked. Every feature must preserve all academic wording, ordering, page ranges, formulas, optional labels, Unit Summaries, and the Full Course Summary.

| Feature ID | Feature Name | Priority | Description | Affected Files | Acceptance Criteria | Testing Notes | Status |
|---|---|---|---|---|---|---|---|
| F-001 | Per-Unit Progress | High | Show checked, total, and percentage values for every Unit in addition to overall progress. | `index.html`, `styles.css`, `app.js` | Each Unit updates immediately; totals are correct; collapsed Units still update; progress persists after refresh. | Test checking and unchecking core and optional items in several Units. | Done in v1 |
| F-002 | Optional Progress Inclusion Policy | High | Add a clearly documented policy and control for whether optional KPs count toward overall and Unit progress. | `index.html`, `app.js`, `README.md` | Default policy is explicit; displayed denominators match the policy; changing policy does not erase saved states. | Test all-core, optional-only, and mixed completion states. | Fixed include-optional policy done; policy toggle remains backlog |
| F-003 | Print-Friendly Mode | High | Provide print CSS that removes controls and navigation while preserving headings, page ranges, formulas, and checkbox states. | `styles.css`, `index.html` | Browser print preview is readable; no clipped cards; Units start cleanly; formulas remain visible. | Test Chrome and Edge print preview in portrait and Save as PDF. | Baseline implemented in v1; production print regression remains |
| F-004 | Mobile-First Navigation Improvements | High | Improve Unit and section navigation for phones, including an accessible menu and clear current-location feedback. | `index.html`, `styles.css`, `app.js` | Navigation is usable at 320 px width; controls remain tappable; no horizontal page overflow. | Test common phone widths and keyboard access. | 320 px navigation baseline done; current-location feedback remains backlog |
| F-005 | Export and Import Progress | Medium | Export checkbox states and progress settings to JSON and restore them later. | `index.html`, `app.js` | Export downloads valid JSON; import restores matching item states; invalid files show a safe error. | Test empty, partial, complete, old-version, and malformed files. | Backlog |
| F-006 | Dark Mode | Medium | Add a light/dark theme toggle and persist the selected theme. | `index.html`, `styles.css`, `app.js` | Theme toggles without reloading; selection persists; formulas and optional sections remain readable. | Test contrast, print mode, and system preference changes. | Backlog |
| F-007 | Formula Index | Medium | Create an index of core formulas that links to the relevant checklist sections without changing source content. | `index.html`, `app.js`, optional generated data | Each formula entry links to a stable anchor; duplicate formulas are handled consistently. | Compare index entries with the locked source and verify MathJax rendering. | Backlog |
| F-008 | Quiz Mode | Medium | Hide selected explanatory lines or convert KP cards into self-testing prompts while preserving the underlying content. | `index.html`, `styles.css`, `app.js` | Study mode restores all text exactly; quiz mode never deletes or rewrites content; progress remains intact. | Switch modes after search, collapse, and refresh. | Backlog |
| F-009 | Version History and Changelog | Low | Display site version, academic-source version, release date, and a human-readable changelog. | `README.md`, `index.html`, optional `CHANGELOG.md` | Version is visible; academic and engineering versions are distinguished; releases are dated. | Verify values match repository releases and deployment. | Backlog |
| F-010 | Teacher Assignment Mode | Low | Allow selected Units or sections to be marked as assigned without changing academic content. | `index.html`, `styles.css`, `app.js` | Assignment markings persist locally; assigned scope is visually clear; student progress remains separate. | Test overlapping assignments and Reset Progress behaviour. | Backlog |

## Recommended Implementation Order

1. F-001 Per-Unit Progress
2. F-002 Optional Progress Inclusion Policy
3. F-003 Print-Friendly Mode
4. F-004 Mobile-First Navigation Improvements
5. F-005 Export and Import Progress
6. Remaining features after baseline regression QA

## Feature Completion Rule

A feature moves to **Done** only after:

- academic-content preservation checks pass;
- all 524 checklist items remain present;
- no formula, page range, or chemical notation is altered;
- existing interactions still work;
- browser console testing reports no errors;
- mobile and print checks pass when relevant.
