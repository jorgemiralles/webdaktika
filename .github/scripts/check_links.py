"""Check that local links, files, anchors and CSS variables in the built site exist."""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1]).resolve()
tokens = (root / "css/tokens.css").read_text(encoding="utf-8")
problems, checked = [], 0

for page in [*root.rglob("*.html"), *root.rglob("*.css")]:
    text = page.read_text(encoding="utf-8")
    name = page.relative_to(root)
    for match in re.finditer(r'(?:href|src)="([^"]+)"|url\("([^"]+)"\)', text):
        link = match.group(1) or match.group(2)
        if re.match(r"(https?|mailto|data):", link):
            continue
        path, _, anchor = link.partition("#")
        target = (page.parent / path).resolve() if path else page
        checked += 1
        # Links must stay inside the site. Root paths would break under /<repo>/.
        if not target.is_relative_to(root) or not target.is_file():
            problems.append(f"{name}: missing file for '{link}'")
        elif anchor and f'id="{anchor}"' not in target.read_text(encoding="utf-8"):
            problems.append(f"{name}: missing anchor for '{link}'")
    for variable in re.findall(r"var\((--[\w-]+)\)", text):
        if f"{variable}:" not in tokens:
            problems.append(f"{name}: undefined CSS variable '{variable}'")

for problem in problems:
    print(f"::error::{problem}")
print(f"Checked {checked} local links; found {len(problems)} problems.")
sys.exit(1 if problems or not checked else 0)
