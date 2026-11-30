## Description

Static website with information about technical online courses.

## Tech stack

HTML, CSS and vanilla JavaScript.

## Environment

### Host and workspace

- The agent runs in a Linux sandbox, with the host working tree mounted directly (direct mode). Edits, commits and branches appear on the host immediately.
- The host appears to be Windows
- Do not create files whose names differ only by case.

### Sandbox

- OS: Debian 13 (trixie), Docker Hardened Images, x86_64
- Kernel: Linux 7.0.14
- Shell: Bash 5.2.37
- Tools: Git 2.47.3, GitHub CLI 2.106.0, Docker 29.10.1, Python 3.14.10, uv 0.13.10
- Package managers: APT 3.0.4 for system packages (`sudo apt-get`, no password needed); uv 0.13.10 and pip 26.3 for Python packages
- Outbound network access is restricted by a firewall.


## Commit style

Use Conventional Commits:
