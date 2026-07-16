---
sidebar_position: 2
---

# Git + GitHub Fluency

**Difficulty:** ★☆☆☆☆
**Time:** 2-3 days

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Mental model first: git is a DAG (directed acyclic graph) of commits; branches are pointers to commits; once this clicks, everything makes sense
- git init, clone, add, commit, push, pull, fetch — the daily core
- Branching: git branch, checkout, switch; why branches are cheap and you should use them constantly
- Merging vs rebasing: merge preserves history; rebase rewrites it linear; understand both, prefer rebase for local cleanup, merge for shared branches
- Resolving merge conflicts without panic: read the markers, edit, add, commit
- git log with useful flags: --oneline, --graph, --all, --decorate
- git diff (unstaged), git diff --staged (staged), git diff HEAD~3 (compare to 3 commits ago)
- git blame: who wrote this line and when — essential for debugging and code archaeology
- git stash, git cherry-pick, git reset (soft/mixed/hard), git revert — the recovery toolkit
- GitHub workflow: fork → clone → branch → commit → push → pull request → review → merge
- .gitignore — what NOT to commit (secrets, build artifacts, .env files)
- Commit message hygiene: imperative mood, subject line under 50 chars, body explains why not what
- Practical: create a GitHub account, push 5 small repos this week; you'll push to GitHub every day for a year
