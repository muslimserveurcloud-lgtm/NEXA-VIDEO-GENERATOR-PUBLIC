# Rename the existing GitHub repository and push NEXA

Run these commands in Termux after extracting this archive and installing/authenticating `gh`.
Replace `OLD_REPO` with the exact current repository name if it differs.

```bash
pkg install git gh unzip -y
gh auth status
cd ~/NEXA-VIDEO-GENERATOR
git init
git branch -M main
git add .
git commit -m "Build NEXA VIDEO GENERATOR in Python"
gh repo rename NEXA-VIDEO-GENERATOR --repo Deku0019523f/OLD_REPO
git remote add origin https://github.com/Deku0019523f/NEXA-VIDEO-GENERATOR.git
git push -u origin main
```

If the repository is owned by a different account, replace `Deku0019523f` with its owner.
Do not run `git init` if you intend to preserve existing commit history. For a history-preserving
conversion, clone the renamed repository first, copy these files into that clone, then commit/push.
The rename command requires permission to administer the repository.
