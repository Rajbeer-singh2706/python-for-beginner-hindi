# Day 30: Git, GitHub and next steps

## Learning objectives
- Explain what Git and GitHub are.
- Save versions of a project with `add` and `commit`.
- Send a project to GitHub with `push`.
- Choose what to learn next.

## Prerequisites
Projects with `uv` (Day 02), files and errors (Days 20 to 22).

## Words to know
- **Git**: a program on your computer that saves versions of your files.
- **GitHub**: a website that stores Git projects online.
- **Repository (repo)**: a project folder that Git tracks.
- **Commit**: one saved version, with a message.

## Steps
1. Install Git from git-scm.com. Check it: `git --version`
2. Tell Git who you are (once):
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```
3. Create the project: `uv init --no-package journal`, then `cd journal`. Copy `starter.py` into it.
4. Start tracking: `git init` (safe even if `uv` already did it).
5. Open `.gitignore` (create it if missing) and add the lines `.venv/` and `journal.txt`.
6. Finish TODO 1 and 2, then run `uv run starter.py`. Expected output on the first run:
   ```text
   Day 30: I learned Git and GitHub
   ```
7. Save a version:
   ```bash
   git status
   git add .
   git commit -m "Add course journal"
   git log --oneline
   ```
8. On github.com, create an account and a new **empty** repository named `journal`.
9. Connect and send (replace `YOUR-NAME`). Sign in when asked.
   ```bash
   git branch -M main
   git remote add origin https://github.com/YOUR-NAME/journal.git
   git push -u origin main
   ```
10. Later changes: `git add .`, `git commit -m "message"`, `git push`.

To copy a repo to another computer use `git clone <url>`. To get new commits use `git pull`.

**Never commit passwords or API keys.**

## Common mistakes
| Message | Fix |
|---|---|
| `not a git repository` | Move into the project folder, or run `git init`. |
| `Author identity unknown` | Do step 2. |
| `remote origin already exists` | `git remote set-url origin <url>` |
| `src refspec main does not match any` | Make a commit first, then check the branch name. |

## Extension challenges (easy to hard)
1. Add a second note and commit it.
2. Write a `README.md` for your journal and push it.
3. Change a file, then read `git diff` before you commit.
4. Add a function that counts the notes, and commit it.
5. Upload your Day 29 library manager as a new repo.

## Recap
Git saves versions. GitHub keeps them online. The daily cycle is edit, add, commit, push.

## What next
You finished 30 days. Build one small project of your own, publish it on GitHub, then study one area: web apps (FastAPI), data analysis (pandas) or automation.
