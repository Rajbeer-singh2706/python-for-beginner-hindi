# Day 29: Set up Git and GitHub

## 1. Git and GitHub
- **Git** is a program on your computer. It saves versions of your files.
- **GitHub** is a website. It keeps a copy of your project online.
- **Repository (repo)** is a project folder that Git tracks.

## 2. Create a GitHub account
1. Open https://github.com in your browser.
2. Click **Sign up**.
3. Enter your email, a strong password and a username. Choose a username that you can show to employers. You may also sign up with Google or Apple.
4. Complete the check that proves you are a person.
5. Open your email and enter the code, or click the link, that GitHub sends.
6. Sign in. Choose the free plan if GitHub asks.
7. Recommended: turn on two-factor authentication in **Settings > Password and authentication**.

## 3. Install Git
**Windows**
1. Open https://git-scm.com and download Git for Windows.
2. Run the file. Keep the default choices and click **Next** until **Install**.
3. Close VS Code and open it again.

**Mac:** open Terminal, type `git --version` and accept the offer to install the developer tools.

**Linux (Ubuntu):** `sudo apt install git`

**Check:** open the terminal in VS Code (**Terminal > New Terminal**) and run:
```bash
git --version
```
A version number means Git is ready.

## 4. Tell Git who you are (once)
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```
Use the email of your GitHub account. This email is visible in public commits. To hide it, use the `noreply` address shown in **Settings > Emails**.

## 5. Create a repository on GitHub
1. Click **+** at the top right, then **New repository**.
2. **Repository name:** `journal`.
3. Choose **Public** (anyone can see it) or **Private**.
4. Do **not** add a README, `.gitignore` or license now. The repo must be empty.
5. Click **Create repository**.
6. Copy the HTTPS address. It ends with `.git`.

## 6. Upload your project
Open your project folder in VS Code. Run these commands one at a time:
```bash
git init
git add .
git commit -m "First version"
git branch -M main
git remote add origin https://github.com/YOUR-NAME/journal.git
git push -u origin main
```
Replace `YOUR-NAME` with your username. A browser window may open. Sign in and allow access. Then refresh the repository page to see your files.

**Before `git add .`:** list private files in a file named `.gitignore`. Never upload passwords or API keys.

## 7. Every day after that
```bash
git add .
git commit -m "What you changed"
git push
```

## 8. Important commands
| Command | What it does |
|---|---|
| `git init` | Start tracking this folder |
| `git status` | Show what changed |
| `git add .` | Choose all changes for the next version |
| `git commit -m "message"` | Save a version |
| `git log --oneline` | Show saved versions |
| `git diff` | Show changed lines not yet added |
| `git push` | Send versions to GitHub |
| `git pull` | Get new versions from GitHub |
| `git clone <url>` | Copy a repo to your computer |

## 9. If you see an error
| Message | Fix |
|---|---|
| `git` is not recognized | Install Git, then restart VS Code |
| `not a git repository` | Open the project folder, or run `git init` |
| `Author identity unknown` | Do section 4 |
| `remote origin already exists` | `git remote set-url origin <url>` |
