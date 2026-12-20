# Microsoft Store listing: Xolve Budget

Everything to paste into Partner Center (https://partner.microsoft.com/dashboard/apps-and-games/overview).

## Product
- **Type:** MSIX or PWA app (not "EXE or MSI app": that route needs a paid signing certificate).
- **Name to reserve:** `Xolve Budget` (must match `DisplayName` in `store/AppxManifest.template.xml`; if it is taken, reserve another and change both `DisplayName` entries there).
- **Package:** `Xolve-Budget-<version>-Store.msix` from the `microsoft-store` artifact of the latest *Build Windows and Mac apps* run. Each new submission needs a higher version (bump `version` in `src-tauri/tauri.conf.json`, `package.json` and `src-tauri/Cargo.toml`).

## Identity → repository variables
Partner Center → the app → **Product management → Product identity**. Copy these three into GitHub → Xolve-it/xolve-budget-desktop → Settings → Secrets and variables → Actions → **Variables**:

| Partner Center | Repository variable |
| --- | --- |
| Package/Identity/Name | `STORE_IDENTITY_NAME` |
| Package/Identity/Publisher (starts with `CN=`) | `STORE_PUBLISHER` |
| Package/Properties/PublisherDisplayName | `STORE_PUBLISHER_NAME` |

Then run the build again. The Store package is named `...-Store.msix` (a `...-TEST.msix` means the variables were missing).

## Pricing and availability
- Markets: all. Price: **Free**. Visibility: public.
- Optional **Budget Plus** subscription (Personal Plus, Business Plus, and three Business Pro tiers that include financial models) is sold on the Xolve website (https://xolve-it.pages.dev/start/budget/) and paid to Xolve directly. Store policy lets non-game apps use their own payment for this; don't set up Store add-ons for it.

## Properties
- Category: **Personal finance**.
- Privacy policy URL: https://xolve-it.pages.dev/budget/privacy/
- Website: https://xolve-it.pages.dev/budget/
- Support contact: get.xolutions@gmail.com
- Product declarations: none of the special ones apply. It does not need Xbox, a pen or a touch screen.
- System requirements: Windows 10 version 1809 or later, x64, 4 GB memory is plenty.

## Restricted capability: runFullTrust (Partner Center asks why)
> Xolve Budget is a desktop app built with Tauri (a Win32 executable showing its interface with Microsoft Edge WebView2). runFullTrust is required for any Win32 desktop app packaged as MSIX. The app saves the budget only on the user's computer and opens Xolve web pages in the user's default browser.

## Age ratings (IARC questionnaire)
- Category: **Utility, productivity, communication or other**.
- Violence, fear, sexuality, gambling, drugs, language: **No** to all.
- Does the app let users interact or exchange content with each other? **No.**
- Does the app share the user's current physical location with other users? **No.**
- Does the app allow purchases of digital goods? **Yes**, to be safe: Budget Plus unlocks My money plan in the app, though it's bought on the Xolve website (the financial model is a service, also ordered on the website).
- Unrestricted internet / web browsing inside the app? **No.**
- Expected rating: 3+ / Everyone.

## Store listing (English)

**Description**

Give every ₦aira a job.

Xolve Budget is a simple, honest budget planner for households, freelancers and small businesses. Plan the month, record money in and out in two taps, and fill savings pots for rent, school fees and December before they're due. Then see where your money will be in 12 months.

• Plan: give every ₦aira a job. See what's ready to plan, what you've spent and what's safe to spend today.
• Track: add money in or out in two taps, across bank, cash, POS and mobile money.
• Pots: spread rent, school fees, festivals and big buys across the months before they're due.
• 12-month forecast: see your cash at the end of each month, with a good-year and a tough-year view, using real inflation figures.
• Insights: where your money goes, month by month.
• Personal and business budgets kept apart, so you pay yourself properly.
• Backups and CSV export, and you can print your plan.

Your figures stay yours. Your budget is saved on your computer: no bank login, and your figures are never sent to Xolve. You create a free Xolve account (Google, Microsoft, email or phone) so we can help you and keep you up to date.

Need more? Xolve builds bank-ready financial models for loans and investors. One tap sends your forecast summary as a starting point, only if you choose to.

**Short description** (shown on some surfaces)
Plan the month, track spending, fill your rent and school-fees pots, and see your next 12 months. Your figures stay on your computer.

**What's new in this version**
A simpler look: a Home screen that tells you what you can spend each day and what needs attention, plain section names with icons, help on every page and a 1-minute tour. Budget calculators (split my money, savings goals, loans, Nigerian take-home pay, break-even). Bring in an existing budget from Excel, Word, PDF or Google Sheets, or scan a paper one with Budget Plus. Download your budget as Excel, Word or PDF, or open it in Google Sheets or Docs.

**Product features** (one per line)
- Monthly plan: give every ₦aira a job
- Track money in and out in two taps
- Savings pots for rent, school fees and festivals
- Money guide: see how your plan compares with recommended ranges for personal and business budgets
- Budget Plus: a money plan made from your own figures, applied in one tap
- 12-month cash forecast with good and tough years
- Personal and business budgets kept apart
- Your figures stay on your computer
- Calculators: split my money, savings goals, loans, take-home pay, break-even and more
- Bring in a budget from Excel, Word, PDF or Google Sheets; scan a paper one with Budget Plus
- Download as Excel, Word or PDF, or open in Google Sheets or Docs
- Backup and print

**Search terms** (up to 7)
budget, budget planner, expense tracker, money, savings, personal finance, naira

**Copyright and trademark info**
© 2026 Xolve

**Screenshots** (desktop, 1920×1080, in this order): `store/screenshots/1-plan.png` … `6-sign-up.png`.

**Store logos:** the 1:1 box art (300×300 or larger) can be `icon-source.png` (1024×1024).
