# Hikmarith automation

## Daily use

Keep using Codeforces Pro. Put files in the appropriate rating folder. Do not rename them for the archive.

Before starting a new session, sync when your working tree is clean:

```bash
git pull --ff-only
```

After solving:

```bash
git add .
git status
git commit -m "Add Codeforces solutions"
git pull --rebase
git push
```

The GitHub Actions workflow runs after pushes to main and commits generated reports. This means your local branch can be behind main after each bot commit; pull before the next session. If rebase reports conflicts, resolve them before pushing. Never force-push just to bypass the bot commit.

## Dashboard controls

`tools/archive_config.json` contains the weekly target (10 files) and rating target (50 each), editable once, never per problem. Add ratings if desired; rating folders are also discovered automatically.

`python3 tools/update_progress.py` regenerates reports locally with cached metadata. Add `--online` to try the Codeforces catalog. The catalog is matched by rating, problem letter, normalized title and explicit ID if present; ambiguous or unavailable matches remain unmatched. No Codeforces credentials or handle are needed. Existing cached matches are used if the API is unavailable. Do not treat this archive as an accepted-submission tracker.

## GitHub Actions

Open Actions → Hikmarith Archive. The workflow runs on pushes to main or via Run workflow. GitHub must allow Actions and the repository token must be permitted to write contents; branch rules may block its bot commit. If a push races with a bot update, retry the workflow or sync and push again; the workflow never force-pushes.

The dashboard reflects the most recent refresh; it is not a continuously updating live clock. Activity uses first Git additions for currently archived files and may reset on renames. No daily maintenance is required.
