# Live dashboard

Enable GitHub Pages once: repository Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save.

Open https://sifrion-jrm.github.io/Hikmarith/ after deployment. The browser reads the newest public JSON snapshot from the dashboard-data branch, falling back to the deployed snapshot if necessary. The website remains deployed from main /docs; data refreshes do not require Pages rebuilds or commits to main. The fallback snapshot bundled on main may be stale and is labeled accordingly.

The archive workflow writes generated reports exclusively to dashboard-data and exports data on push and at minute 17 and 47 each hour (GitHub may delay schedules). Run it manually in Actions → Hikmarith Archive → Run workflow if needed. The browser Refresh data button reloads the latest published snapshot; it does not trigger an API job.

The Codeforces handle is EtherealMashfe (change HANDLE in tools/live_dashboard.py if needed). Anonymous public user.info, user.rating and user.status calls are used. No credentials are needed. Accepted problems are deduplicated by contest ID + index; history is capped at 10,000 submissions and marked if truncated. API errors retain the last successful snapshot and display a warning. Archive activity uses Git first-add dates; solving activity uses first accepted dates in Bangladesh time. Unrated users and missing data are displayed without invented values.

To preview locally, from the repo root: python3 -m http.server 8000 then open http://localhost:8000/docs/ .
