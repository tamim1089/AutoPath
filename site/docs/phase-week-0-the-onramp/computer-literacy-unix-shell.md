---
sidebar_position: 1
---

# Computer Literacy + Unix Shell

**Difficulty:** ★☆☆☆☆
**Time:** 3-5 days

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Install Linux (Ubuntu/Fedora/Arch) or use WSL2 on Windows; macOS terminal also fine for now
- File system navigation: cd, ls, pwd, tree, find — the four commands you'll use 100 times a day
- File ops: cp, mv, rm (careful with -rf), cat, less, head, tail
- Pipes and redirection: | sends stdout to next command, > writes to file, >> appends, 2>&1 merges stderr into stdout
- Text processing: grep (search), sed (replace), awk (column processing), cut, sort, uniq, wc
- Process management: ps, top/htop, kill, jobs, fg, bg, nohup, &
- Pick an editor: Neovim with kickstart.nvim (best long-term), Helix (modern alternative), or VSCode (easiest start)
- Pick a shell config: zsh + oh-my-zsh, or fish (more modern), or pure bash
- Tmux or Zellij: multiple terminal panes in one window — essential for any real work
- Environment variables: PATH, HOME, what export does, why ~/.bashrc and ~/.zshrc exist
- SSH basics: ssh-keygen, ssh-copy-id, ~/.ssh/config — you'll need this for cloud/GPU work later
- Package managers: apt (Ubuntu), brew (Mac), pacman (Arch) — install software without GUI
- Why this matters: you'll LIVE in a terminal from Week 1 forward; if it scares you now, Week 1 is impossible
