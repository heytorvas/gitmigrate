# GitMigrate

### This project contains a set of automation scripts to consolidate multiple individual GitHub repositories into this single monorepo while preserving the full commit history of every project.

## 🚀 Overview

The migration uses git subtree to merge independent repositories into specific subdirectories. This ensures that every commit, author, and timestamp is preserved within this new structure.

### 📋 Prerequisites

Before running the scripts, ensure you have the following installed and configured:

1. Python 3.x: To run the migration and cleanup automation.
2. GitHub CLI (gh): Required for the bulk deletion of old repositories
    - Installation: `winget install --id GitHub.cli (Windows)` or `brew install gh` (macOS).
    - Authentication: Run `gh auth login`.
3. Correct Permissions: The CLI needs explicit permission to delete repositories. Run this command to ensure you have the necessary scope:
```Bash
gh auth refresh -h github.com -s delete_repo
```

## 🛠️ Execution Steps
1. Migration
    1. Configure the REPOSITORIES list in migrate.py with your old repository names.

    2. Run the script:
    ```Bash
    python migrate.py
    ```

    3. Verify the local folders and history:
    ```Bash
    git log --oneline --graph --all
    ```

2. Push to GitHub
Upload the consolidated history to the new main repository:
```Bash
git push origin main
```

3. Cleanup (Optional)

Once you are 100% sure the migration was successful and the files are visible on GitHub, run the cleanup script to delete the old standalone repositories:
```Bash
python cleanup.py
```