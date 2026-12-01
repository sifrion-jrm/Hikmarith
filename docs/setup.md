# Local workflow

Open the repository in VS Code. Keep solutions in their rating folders and let the Codeforces extension name them normally.

```bash
git add .
git status
git commit -m "Add Codeforces solutions"
git push
```

You can also use VS Code's Source Control panel. The homepage requires no solution-count updates. The optional file index can be refreshed with `python3 tools/update_progress.py` before committing; it never changes your filenames or C++ code.

If changes were made directly on GitHub, use `git pull --ff-only` when your working tree is clean.
