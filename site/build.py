#!/usr/bin/env python3
"""Render the catalog's index.json as a static page: build.py <index.json> <out.html>"""
import html
import json
import sys

REPO = "bacv/logos-modules"
CATALOG_URL = f"https://raw.githubusercontent.com/{REPO}/main/logos-repo.json"
e = html.escape

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>bacv's Logos modules</title>
<style>
:root { color-scheme: light dark; --line: light-dark(#d9d9d4, #3a3a38); --soft: light-dark(#62625c, #a5a59e); }
* { box-sizing: border-box; }
body { margin: 0 auto; max-width: 44rem; padding: 3rem 1.25rem; font: 1rem/1.55 system-ui, sans-serif;
       background: light-dark(#fbfbf9, #1a1a19); color: light-dark(#1c1c1a, #ecece7); }
h1 { font-size: 1.75rem; line-height: 1.2; margin: 0 0 1.5rem; }
h2 { font-size: 1.15rem; margin: 0; }
p { margin: .35rem 0; }
.add { display: flex; gap: .5rem; margin: .75rem 0 2.5rem; }
.add input { flex: 1; min-width: 0; font: .875rem ui-monospace, monospace; }
input, button { padding: .6rem .75rem; border: 1px solid var(--line); border-radius: 6px; background: transparent; color: inherit; }
button { font: inherit; cursor: pointer; }
article { border-top: 1px solid var(--line); padding: 1.25rem 0; }
.meta { color: var(--soft); font-size: .875rem; }
a { color: inherit; }
</style>
</head>
<body>
<h1>bacv's Logos modules</h1>
<label for="url">Add this package repository in Logos Basecamp:</label>
<div class="add"><input id="url" readonly value="@URL@"><button id="copy">Copy</button></div>
<main>@MODULES@</main>
<p class="meta"><a href="https://github.com/@REPO@">Source on GitHub</a></p>
<script>
document.getElementById("copy").onclick = async (ev) => {
  const url = document.getElementById("url");
  url.select();
  try { await navigator.clipboard.writeText(url.value); ev.target.textContent = "Copied"; } catch {}
};
</script>
</body>
</html>
"""


def module(pkg):
    latest = max(pkg["versions"], key=lambda v: v["releasedAt"])
    m = latest["manifest"]
    platforms = ", ".join(sorted(h.split("/")[1] for h in m["hashes"] if h.startswith("variants/")))
    details = [f"v{m['version']}", latest["releasedAt"][:10], platforms]
    return (
        f"<article><h2>{e(m.get('display_name') or pkg['name'])}</h2>"
        f"<p>{e(m.get('description', ''))}</p>"
        f"<p class=\"meta\">{e(' · '.join(d for d in details if d))} · "
        f"<a href=\"{e(latest['url'])}\">Download .lgx</a></p></article>"
    )


with open(sys.argv[1]) as f:
    packages = json.load(f)["packages"]
modules = "".join(module(p) for p in packages if p["versions"]) or "<p>No modules published yet.</p>"
with open(sys.argv[2], "w") as f:
    f.write(PAGE.replace("@URL@", CATALOG_URL).replace("@REPO@", REPO).replace("@MODULES@", modules))
