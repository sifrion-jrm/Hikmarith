# Live dashboard

Enable GitHub Pages once: repository Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save.

Open https://sifrion-jrm.github.io/Hikmarith/ after deployment. The browser reads the newest public JSON snapshot from main, falling back to the deployed snapshot if necessary. This avoids relying on Pages rebuilds from bot commits.

The existing archive workflow exports data on push and at minute 17 and 47 each hour (GitHub may delay schedules). Run it manually in Actions → Hikmarith Archive → Run workflow if needed. The browser Refresh data button reloads the latest published snapshot; it does not trigger an API job.

The Codeforces handle is EtherealMashfe (change HANDLE in tools/live_dashboard.py if needed). Anonymous public user.info, user.rating and user.status calls are used. No credentials are needed. Accepted problems are deduplicated by contest ID + index; history is capped at 10,000 submissions and marked if truncated. API errors retain the last successful snapshot and display a warning. Archive activity uses Git first-add dates; solving activity uses first accepted dates in Bangladesh time. Unrated users and missing data are displayed without invented values.

To preview locally, from the repo root: python3 -m http.server 8000 then open http://localhost:8000/docs/ .
