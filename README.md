# Xolve Budget for Windows and Mac

Desktop apps for the [Xolve Budget Planner](https://xolve-it.pages.dev/budget/), built with [Tauri](https://tauri.app).

- The app bundles the same planner files as the website (`budget/`, `css/budget.css`, `js/budget.js`, `js/pricing.js`
  from [Xolve-it/xolve-it.github.io](https://github.com/Xolve-it/xolve-it.github.io)), so it works offline.
- Budgets are saved on the computer only. Links to the rest of the Xolve site open in the person's browser.
- The planner counts itself (a random install id, no figures) via the Xolve API, like the website does.

## Downloads

- Windows: [Xolve-Budget-Setup.exe](https://github.com/Xolve-it/xolve-budget-desktop/releases/latest/download/Xolve-Budget-Setup.exe)
- Mac (Apple silicon and Intel): [Xolve-Budget.dmg](https://github.com/Xolve-it/xolve-budget-desktop/releases/latest/download/Xolve-Budget.dmg)

The apps are not yet code-signed, so Windows SmartScreen shows "Windows protected your PC" (click **More info → Run anyway**)
and macOS asks you to allow the app in **System Settings → Privacy & Security → Open Anyway**.

## Releasing a new version

1. Change the planner on the website as usual.
2. Bump `version` in `src-tauri/tauri.conf.json` (and `Cargo.toml`, `package.json`).
3. Run the **Build Windows and Mac apps** workflow (Actions tab), or push a tag like `v1.2.0`.
