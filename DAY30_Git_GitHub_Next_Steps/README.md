# Day 30: Git, GitHub and Next Steps

## 1. Learning objectives

- Explain Git and GitHub.
- Save versions with commits.
- Ignore files that must not be shared.
- Push a project to GitHub.
- Choose what to learn next.

The project uses:

- VS Code terminal and uv (Days 01 and 02)
- Any of your projects

## 2. Project brief

**Git** saves versions of your project. **GitHub** stores a copy online. Install Git from git-scm.com. Put `solution.py` in a new folder and publish it. Never commit passwords or keys.

Sample run:

```text
1. Bill splitter
2. Number game
3. Contact book
4. Library manager
30 days complete
```

## 3. Step-by-step build

### Step 1: Set your name

Run these once. Use your own name and email.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### Step 2: Make a repository

A **repository** is a project that Git tracks. `.gitignore` lists files to skip.

```bash
git init
git status
```

### Step 3: Commit

A **commit** is a saved version.

```bash
git add .
git commit -m "Add first version"
git log --oneline
```

### Step 4: Push to GitHub

Create an empty repository on github.com. Then use its address.

```bash
git remote add origin https://github.com/YOUR-NAME/YOUR-REPO.git
git branch -M main
git push -u origin main
```

### Step 5: Next steps

Choose one path: web apps, data work or automation. Build one small project each month.

```bash
git add .
git commit -m "Improve output"
git push
```

## 4. Common mistakes

### Mistake 1: Commit without checking

```python
total = 10
print(totl)
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(totl)
          ^^^^
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

Meaning: Run the code before you commit.

### Mistake 2: Secret inside code

```python
password = "abc123"
print("Do not commit:", password)
```

This code gives no error message.

```text
Do not commit: abc123
```

Meaning: Remove secrets from code before `git add`.

## 5. Extension challenges

1. Write a README text for your project.
2. Add a version number to your program.
3. Print a list of skills you learned.
4. Save your next three goals to a file.
5. Count the projects in a list.

### Extension solutions

**1.** Write a README text for your project.

```python
with open("README.md", "w") as f:
    f.write("# My project")
print(open("README.md").read())
```

```text
# My project
```

**2.** Add a version number to your program.

```python
VERSION = "1.1"
print(f"Version {VERSION}")
```

```text
Version 1.1
```

**3.** Print a list of skills you learned.

```python
for skill in ["loops", "functions", "classes"]:
    print(skill)
```

```text
loops
functions
classes
```

**4.** Save your next three goals to a file.

```python
with open("goals.txt", "w") as f:
    f.write("APIs\nSQL\nGit\n")
print(open("goals.txt").read())
```

```text
APIs
SQL
Git
```

**5.** Count the projects in a list.

```python
print(len(["a", "b", "c", "d"]))
```

```text
4
```

## 6. Recap

- Commit small changes.
- Push to keep an online copy.
- Keep secrets out.
- Keep building.

You have finished Python in 30 Days.
