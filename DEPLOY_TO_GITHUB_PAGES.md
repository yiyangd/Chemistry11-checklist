# Deploy Chemistry11-checklist to GitHub Pages

The site is a static, no-build project. Publish the repository root from `main` after the interactive-site Pull Request has been reviewed and merged.

1. Open the GitHub repository.
2. Go to Settings → Pages.
3. Choose Deploy from a branch.
4. Select `main`.
5. Select `/root`.
6. Save.
7. Wait for deployment.
8. Open:

   `https://GITHUB_USERNAME.github.io/Chemistry11-checklist/`

Replace `GITHUB_USERNAME` with the repository owner's GitHub username.

## Post-deployment checks

- Confirm the home page and a deliberately invalid path both load correctly.
- Confirm the invalid path shows `404.html` and its relative home link works.
- Confirm formulas render when internet access is available.
- Check and refresh one Knowledge Point to confirm progress persistence on the deployed origin.
- Re-run the navigation, search, mobile-width, print-preview, and console checks from `CODEX_QA_CHECKLIST.md`.

GitHub Pages serves this project under a repository subdirectory, so all site-owned paths must remain relative.
