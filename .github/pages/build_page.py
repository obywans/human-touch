#!/usr/bin/env python3
"""Build the GitHub Pages project page from README.md. Usage: build_page.py OUTPUT.html
Needs pandoc and the gh CLI. Environment: REPO (owner/name), PAGE_TITLE, PAGE_TAG, GH_TOKEN."""
import html
import json
import os
import re
import subprocess
import sys

repo = os.environ["REPO"]
name = repo.split("/")[1]
title, tag = os.environ["PAGE_TITLE"], os.environ["PAGE_TAG"]
out = sys.argv[1]

CSS = """:root{--bg:#f7f8fa;--card:#fff;--ink:#1d2733;--mut:#5b6b7b;--acc:#1a5fd0;--line:#dde3ea;--code:#eef1f5}
@media(prefers-color-scheme:dark){:root{--bg:#0e1621;--card:#16212e;--ink:#e6edf3;--mut:#9fb0c0;--acc:#58a6ff;--line:#26384a;--code:#0b121b}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}
a{color:var(--acc)}header{background:linear-gradient(135deg,#0f2b46,#1f4e79);color:#fff;padding:56px 20px 44px}
.wrap{max-width:860px;margin:0 auto}h1.t{margin:0 0 8px;font-size:2.2rem}.tag{margin:0 0 22px;font-size:1.1rem;opacity:.9}
.btn{display:inline-block;margin:0 10px 10px 0;padding:10px 18px;border-radius:6px;background:#fff;color:#0f2b46;text-decoration:none;font-weight:600}
.btn.alt{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.6)}
main{padding:28px 20px 40px}article{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px 28px 24px}
article{overflow-wrap:anywhere}pre,table{overflow-wrap:normal}article img{max-width:100%;height:auto}pre,code{background:var(--code);border-radius:4px}
code{padding:2px 5px;font-size:.92em}pre{padding:14px;overflow:auto}pre code{padding:0}
.scroll{overflow:auto;max-width:100%;margin:1em 0}table{border-collapse:collapse}th,td{border:1px solid var(--line);padding:6px 10px;text-align:left}
h2,h3{margin-top:1.8em}blockquote{margin:1em 0;padding:.2em 1em;border-left:4px solid var(--acc);color:var(--mut)}
footer{max-width:860px;margin:0 auto;padding:0 20px 40px;color:var(--mut);font-size:.9rem}
a:focus-visible,pre:focus-visible,.scroll:focus-visible{outline:3px solid #ffbf47;outline-offset:2px}"""

# Paragraphs in Spanish or Romanian are not part of the English-only page.
NOT_EN = re.compile(r"""[¿¡ñ]|\b(para|palabras|puedo|qué|cómo|español|sencillas|programa|nuevo)\b|Română|Español""", re.I)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+")


def esc(s):
    return html.escape(s, quote=True)


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


md = open("README.md", encoding="utf-8").read()
md = "\n\n".join(b for b in re.split(r"\n\s*\n", md) if not NOT_EN.search(b))
# Real addresses stay out of the page; example.com addresses in code samples stay.
md = EMAIL.sub(lambda m: m.group(0) if m.group(0).endswith("@example.com") else "(contact through GitHub issues)", md)
md = md.replace("Contact: (contact through GitHub issues)", "Contact: through GitHub issues")
md = re.sub(r"\n\n\(contact through GitHub issues\)", "\n\nContact: through GitHub issues", md)

body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"], input=md, capture_output=True,
                      text=True, check=True).stdout
# The page header already shows the title, also when the README starts with a picture.
body = re.sub(r"<h1[^>]*>[\s\S]*?</h1>", "", body, count=1)
# This page has no script that draws Mermaid diagrams, and GitHub has one.
body = re.sub(r'<pre\s[^>]*\bmermaid\b[^>]*>[\s\S]*?</pre>',
              f'<p><a href="https://github.com/obywans/{name}#readme">See the diagram on GitHub</a></p>', body)
body = body.replace("<table", '<div class="scroll"><table').replace("</table>", "</table></div>")
raw = f"https://raw.githubusercontent.com/obywans/{name}/main/"
blob = f"https://github.com/obywans/{name}/blob/main/"
body = re.sub(r'src="(?!https?:|data:|#)([^"]+)"', lambda m: f'src="{raw}{m.group(1).removeprefix("./")}"', body)
body = re.sub(r'href="(?!https?:|mailto:|#)([^"]+)"', lambda m: f'href="{blob}{m.group(1).removeprefix("./")}"', body)
body = re.sub(r'href="mailto:[^"]*"', f'href="https://github.com/obywans/{name}/issues"', body)

info = json.loads(gh("repo", "view", repo, "--json", "description,licenseInfo") or "{}")
desc = info.get("description") or tag
lic = (info.get("licenseInfo") or {}).get("name") or ""
release = gh("release", "view", "--repo", repo, "--json", "tagName") is not None
rel_btn = f'<a class="btn alt" href="https://github.com/obywans/{name}/releases/latest">Latest release</a>' if release else ""
lic_txt = f"Licence: {esc(lic)}. " if lic else ""

url = f"https://obywans.github.io/{name}/"
# Cards on the home page have these pictures. Cairward has none.
picture = f"https://obywans.github.io/img/{name.lower()}.jpg" if name != "cairward" else ""
og_image = f'<meta property="og:image" content="{picture}">' if picture else ""
# Only a block that scrolls becomes a keyboard stop.
SCRIPT = """function stops(){document.querySelectorAll("pre,.scroll").forEach(function(e){
if(e.scrollWidth>e.clientWidth)e.tabIndex=0;else e.removeAttribute("tabindex")})}
stops();addEventListener("resize",stops);addEventListener("load",stops)"""

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | obywans</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}"><link rel="icon" href="https://obywans.github.io/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">{og_image}
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<style>
{CSS}
</style></head><body>
<header><div class="wrap"><h1 class="t">{esc(title)}</h1><p class="tag">{esc(desc)}</p>
<a class="btn" href="https://github.com/obywans/{name}">View on GitHub</a>{rel_btn}
<a class="btn alt" href="https://obywans.github.io/">All projects</a></div></header>
<main><div class="wrap"><article>
{body}
</article></div></main>
<footer>{lic_txt}Source and issues:
<a href="https://github.com/obywans/{name}">github.com/obywans/{name}</a>.
Published by <a href="https://github.com/obywans">obywans</a>.</footer>
<script>{SCRIPT}</script>
</body></html>
"""
with open(out, "w", encoding="utf-8") as f:
    f.write(page)
