# Day 30: Git, GitHub and Next Steps

## 1. Learning objectives

* Explain the difference between Git and GitHub.
* Save versions of a project with commits.
* Ignore files that must not be shared.
* Push a project to GitHub.

From earlier lessons you will use:

* A project folder made with `uv` (Day 02)
* One of your course projects (Days 09, 16, 23, 29)

## 2. Lesson overview

**Git** is a program that saves versions of your files. **GitHub** is a website that stores Git projects online. Install Git from git-scm.com and make a free GitHub account.

Type the commands below in the VS Code terminal, inside your project folder. Replace names in `<...>` with your own.

## 3. Concepts

### 1. Set up Git once

Tell Git your name and email. They are added to every commit. GitHub can give you a private "noreply" email in its settings.

```text
git --version
git config --global user.name "<your name>"
git config --global user.email "<your email>"
```

### 2. Save a version

`git init` starts a repository. `git add` chooses files. `git commit` saves a version with a message.

```text
git init
git status
git add .
git commit -m "Add contact book"
git log --oneline
```

### 3. Ignore files

A `.gitignore` file lists what Git must not save. This folder has one. Never commit passwords or keys.

```text
.venv/
__pycache__/
contacts.json
.env
```

### 4. Push to GitHub

Create an empty repository on GitHub. Connect your folder to it and send your commits.

```text
git branch -M main
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main
```

### 5. Next steps

Practise by building small programs. Choose one direction: web (FastAPI), data analysis (pandas) or automation scripts. Add a `README.md` to each project.

```text
git add README.md
git commit -m "Add README"
git push
```

## 4. Common mistakes

### Mistake 1: Not a repository

```text
git status
```

Error message:

```text
fatal: not a git repository (or any of the parent directories): .git
```

Meaning: Go to your project folder, or run `git init` there.

### Mistake 2: File name does not exist

```text
git init -q && git add notes.txt
```

Error message:

```text
fatal: pathspec 'notes.txt' did not match any files
```

Meaning: Check the file name with `ls`.

### Mistake 3: No remote set

```text
git init -q && git push
```

Error message:

```text
fatal: No configured push destination.
Either specify the URL from the command-line or configure a remote repository using

    git remote add <name> <url>

and then push using the remote name

    git push <name>
```

Meaning: Add the GitHub address with `git remote add origin`.

## 5. Practice tasks

1. Commit `starter.py`, change it and commit again.
2. Look at the difference with `git diff` before a commit.
3. Add a README that explains how to run your project.
4. Push your Day 23 contact book to GitHub.
5. Push your Day 29 library manager to a second repository.
6. Edit the README on GitHub, then run `git pull`.

## 6. Recap and preview

* Git saves versions and GitHub stores them online.
* The cycle is change, add, commit, push.
* `.gitignore` keeps private and generated files out.

This is the last day of the course. Keep building small projects and share them.
