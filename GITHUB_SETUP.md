# GitHub Setup Instructions

Your local git repository is ready! Now follow these steps to push it to GitHub:

## Step 1: Create the Repository on GitHub

1. Go to https://github.com/new
2. Enter repository name: `sultan-advisory-coaching-program`
3. Description: "12-Month AI Executive Coaching Program - Transform business leaders into tech-fluent AI executives"
4. Choose visibility:
   - ✅ **Public** (selected) - Anyone can see the code
   - Private - Only you can see it
5. Do NOT initialize with README (we already have one)
6. Click "Create repository"

## Step 2: Push from Your Computer

After creating the repository, run these commands:

```bash
cd /Users/nayem/Documents/sultan-advisory-student-omar

# Option A: Using HTTPS (enter GitHub token when prompted)
git remote set-url origin https://github.com/shnartho/sultan-advisory-coaching-program.git
git push -u origin main

# Option B: Using SSH (if you have SSH keys configured)
git remote set-url origin git@github.com:shnartho/sultan-advisory-coaching-program.git
git push -u origin main
```

## If You Get Errors:

**Error: "Permission denied (publickey)"**
- Use HTTPS instead: `git remote set-url origin https://github.com/shnartho/sultan-advisory-coaching-program.git`

**Error: "terminal prompts disabled"**
- Create a GitHub Personal Access Token:
  1. Go to https://github.com/settings/tokens
  2. Click "Generate new token (classic)"
  3. Give it `repo` scope
  4. Copy the token
  5. Use it as your password when git prompts

**Error: "Repository not found"**
- Make sure you created the repository on GitHub first at https://github.com/new

## Once Pushed Successfully:

Your repository will be at: https://github.com/shnartho/sultan-advisory-coaching-program

You'll see:
✅ All project files
✅ Full git history
✅ GitHub Actions running tests automatically
✅ README displayed on the homepage

---

**Need help?** See GitHub's guide: https://docs.github.com/en/get-started/importing-your-projects-to-github/importing-a-repository-with-github-cli
