## Description

Static website with information about technical online courses.

## Tech stack

HTML, CSS and vanilla JavaScript. No framework, build step or package dependencies.

## Project structure

- `index.html`: home page (programs, audience, about)
- `privacy-policy/index.html`: privacy policy
- `css/tokens.css`: design tokens as CSS variables
- `css/styles.css`: page and component styles
- `js/main.js`: light/dark theme switch, saved in `localStorage`
- `assets/`: images and self-hosted Clear Sans fonts, with their license
- `DESIGN.md`: design tokens and contrast rules
- `.github/workflows/pages.yml`: link check and GitHub Pages deployment
- `.github/scripts/check_links.py`: checks local links, anchors and CSS variables

## Rules

- `DESIGN.md` is the source of truth for design. Keep `css/tokens.css` in sync with it, and use tokens instead of hard-coded values.
- Use only the color pairs listed in the contrast rules of `DESIGN.md`. Check the contrast of any new pair against WCAG 2.2 AA.
- Support light and dark modes, phones and desktops, keyboard focus and reduced motion.
- Use relative links (`css/styles.css`, `../index.html`), never root paths (`/css/...`).
- Content comes from the owner. Do not invent course details, prices, testimonials or results.
- The blog is not part of this site.
- The site has no advertising or analytics code. Do not add tracking or cookies without a consent banner and a matching update to the privacy policy.
- When the site's data use changes, update `privacy-policy/index.html` and its "Last updated" date.

## Deployment

- A push to `main` runs `.github/workflows/pages.yml` only when published files or the pipeline (`pages.yml`, `check_links.py`) change: it checks links, then deploys to GitHub Pages. Pull requests to `main` with such changes only run the check. Other changes (docs, `.gitignore`) do not deploy; run the workflow by hand from the Actions tab if needed.
- Only `index.html`, `privacy-policy/`, `css/`, `js/` and `assets/` are published. Add new top-level pages or folders to the "Assemble site" step and to the workflow's `paths` filter.
- Run the link check locally: copy those paths into a temporary folder, then run `python3 .github/scripts/check_links.py <folder>`.
- Custom domain: `daktika.com`, with `www.daktika.com` redirecting to it. Default address: https://jorgemiralles.github.io/webdaktika/
- DNS is managed at Hostinger. Do not change email records (MX, SPF, DKIM, DMARC, autoconfig, autodiscover) or the `app` and `asuid` records used by Azure.

## Environment

### Host and workspace

- The agent runs in a Linux sandbox, with the host working tree mounted directly (direct mode). Edits, commits and branches appear on the host immediately.
- The host appears to be Windows.
- Do not create files whose names differ only by case.

### Sandbox

- OS: Debian 13 (trixie), Docker Hardened Images, x86_64
- Kernel: Linux 7.0.14
- Shell: Bash 5.2.37
- Tools: Git 2.47.3, Chromium 156 (for screenshots), GitHub CLI 2.106.0, Docker 29.10.1, Python 3.14.10, uv 0.13.10
- Package managers: APT 3.0.4 for system packages (`sudo apt-get`, no password needed); uv 0.13.10 and pip 26.3 for Python packages
- Outbound network access is restricted by a firewall.

## Commit style

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), for example `feat: add course page` or `fix: correct footer link`. Work on a branch and merge into `main`.
