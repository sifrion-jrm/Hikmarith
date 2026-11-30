# Publish Hikmarith

This starter kit contains branding, documentation and a progress generator. It does not contain your existing solutions, does not create a GitHub repository by itself, and intentionally does not choose a software license for you.

## Existing folder

Open your existing root Codeforces folder (the one containing `800/`) in a terminal. Extract the ZIP into it with `unzip -n /path/to/Hikmarith-Starter.zip`. The `-n` flag preserves existing files. If any starter files were skipped, review and merge them manually if needed. Your folder can optionally be renamed Hikmarith later; this does not change the GitHub repository name.

## First push on CachyOS

```bash
sudo pacman -S --needed git github-cli python unzip
gh auth login
gh auth setup-git
```

Set your Git identity if you have not already (`git config --global user.name` and `git config --global user.email`). Use your own name and your preferred GitHub email or GitHub-provided no-reply email. In the repository root:

```bash
python3 tools/update_progress.py
git init -b main
git add .
git status
git commit -m "Initialize Hikmarith archive"
gh repo create Hikmarith --public --source=. --remote=origin --push
```

These commands assume that your local folder is not already a Git repository and that you do not already have a GitHub repository named Hikmarith. If either exists, do not blindly rerun the initialization or repository creation steps. Check `git status` and `git remote -v` first. Review staged files before committing; do not publish credentials or private coursework.

## Repository identity

- Name: `Hikmarith`
- Description: `Wisdom through logic. An open archive of C++ solutions, algorithms, competitive programming and collective learning.`
- Topics: `codeforces`, `cpp`, `competitive-programming`, `algorithms`, `stl`, `problem-solving`, `icpc`
- Social preview: `assets/banner.png` (1280 × 640), upload in repository Settings → General → Social preview, if available.
- Logo: `assets/logo.png` (512 × 512), usable for a project organization avatar or elsewhere.
- Brand colors: forest `#101C19`, antique gold `#C9AF73`, ivory `#E4D5B2`.

The assets are original vector recreations of the selected concept, not a verified trademark. No uniqueness claim is made. A public repository does not automatically grant an open-source license. If you intend to permit code reuse, choose a license deliberately and only license code you have rights to.

## Daily workflow

```bash
python3 tools/update_progress.py
git add .
git status
git commit -m "Add Codeforces practice solutions"
git push
```

You can also stage, commit and push from VS Code's Source Control panel. Use a distinctive commit message and only publish after checking the code and any contest rules.
