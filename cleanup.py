import subprocess
import sys

# --- CONFIGURATION ---
GITHUB_USERNAME = "<USERNAME>"
REPOSITORIES = [
    "<REPONAME>"
]

def run_command(command):
    """Executes a shell command and returns output and error."""
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout.strip(), result.stderr.strip()

def delete_repositories():
    print(f"⚠️  DANGER ZONE ⚠️")
    print(f"This will permanently delete {len(REPOSITORIES)} repositories from @{GITHUB_USERNAME}.")
    
    # Final confirmation
    confirm = input(f"Are you absolutely sure? Type '{GITHUB_USERNAME}' to confirm: ")
    if confirm != GITHUB_USERNAME:
        print("Verification failed. Aborting cleanup.")
        sys.exit()

    for repo in REPOSITORIES:
        full_repo_path = f"{GITHUB_USERNAME}/{repo}"
        print(f"🗑️  Deleting {full_repo_path}...")
        
        # Using GitHub CLI to delete without interactive prompt
        stdout, stderr = run_command(f"gh repo delete {full_repo_path} --yes")
        
        if stderr and "not found" in stderr.lower():
            print(f"❓ Repo {repo} not found. (Already deleted?)")
        elif stderr:
            print(f"❌ Error deleting {repo}: {stderr}")
        else:
            print(f"✅ Deleted {repo}")

if __name__ == "__main__":
    delete_repositories()
    print("\nCleanup complete.")