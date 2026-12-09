# Hikmarith automation

## Daily use

Keep your solutions in the appropriate rating folders with the editor's original filenames. The `main` branch is your coding branch; `dashboard-data` is a generated read-only mirror for reports.

Use your updated `hikpush "Solved new problems"` command, or stage C++ solutions, commit, pull with rebase, then push. Do not run the report generator in your regular working tree or manually commit generated reports.

## Dashboard

[Live dashboard](https://sifrion-jrm.github.io/Hikmarith/) · [Problem index](https://github.com/sifrion-jrm/Hikmarith/blob/dashboard-data/docs/problem-index.md) · [Topics](https://github.com/sifrion-jrm/Hikmarith/blob/dashboard-data/docs/topics.md) · [Activity](https://github.com/sifrion-jrm/Hikmarith/blob/dashboard-data/docs/activity.md)

GitHub Actions runs on pushes to main, every 30 minutes approximately, or on manual dispatch. It checks out main with full Git history, restores the previous report cache from dashboard-data, regenerates reports, and pushes a fast-forward commit exclusively to dashboard-data. Main is never updated by the report job. The report branch mirrors the source snapshot to keep relative solution links valid. No force push or merge from the report branch is needed.

Edit tools/archive_config.json to change practice targets. Codeforces metadata matches conservatively; API failures preserve the last available data. Archive dates describe Git first additions, not solve dates. Accepted problem statistics come separately from the public Codeforces API.

If the workflow fails, inspect Actions → Hikmarith Archive and rerun it. For local preview, run the generator only in a disposable clone, or serve the site as described in [dashboard setup](dashboard-setup.md).
