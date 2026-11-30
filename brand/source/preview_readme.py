#!/usr/bin/env python3
"""Preview a GitHub README in light and dark themes and verify every link and image.

    .venv/bin/python -I brand/source/preview_readme.py profile/README.md

* Renders Markdown with GitHub's published stylesheet (github-markdown-css, MIT),
  resolving each <picture> the way GitHub does for that theme, then screenshots it
  with headless Chrome into brand/previews/.
* Checks that every relative image/link exists, and that every external link answers.
This is an approximation of GitHub's renderer. Confirm on github.com after publishing.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request

import markdown
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(os.path.dirname(HERE), "previews")
CACHE = os.path.join(HERE, ".cache")
CSS = {
    "light": "https://cdn.jsdelivr.net/npm/github-markdown-css@5.8.1/github-markdown-light.css",
    "dark": "https://cdn.jsdelivr.net/npm/github-markdown-css@5.8.1/github-markdown-dark.css",
}
PAGE_BG = {"light": "#ffffff", "dark": "#0d1117"}
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")


def css(theme):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, os.path.basename(CSS[theme]))
    if not os.path.exists(path):
        urllib.request.urlretrieve(CSS[theme], path)
    return open(path, encoding="utf-8").read()


ALERT = re.compile(r"^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\n((?:>.*\n?)*)", re.M)


def alerts(md):
    def rep(m):
        body = re.sub(r"^> ?", "", m.group(2), flags=re.M)
        inner = markdown.markdown(body)
        return (f'<div class="markdown-alert markdown-alert-{m.group(1).lower()}">'
                f'<p class="markdown-alert-title">{m.group(1).title()}</p>{inner}</div>\n')
    return ALERT.sub(rep, md)


PICTURE = re.compile(r"<picture>(.*?)</picture>", re.S)


def resolve_pictures(src, theme):
    """Replace each <picture> with the <img> GitHub would show for `theme`."""
    def rep(m):
        block = m.group(1)
        img = re.search(r"<img\b[^>]*>", block).group(0)
        for media, srcset in re.findall(r'<source[^>]*media="([^"]+)"[^>]*srcset="([^"]+)"', block):
            if f"prefers-color-scheme: {theme}" in media:
                return re.sub(r'src="[^"]+"', f'src="{srcset}"', img)
        return img
    return PICTURE.sub(rep, src)


def render(readme, theme):
    md = open(readme, encoding="utf-8").read()
    md = resolve_pictures(alerts(md), theme)
    body = markdown.markdown(md, extensions=["tables", "md_in_html"])
    base = "file://" + os.path.dirname(os.path.abspath(readme)) + "/"
    alert_css = (".markdown-alert{padding:.5rem 1rem;margin-bottom:16px;border-left:.25em solid #4493f8;color:inherit}"
                 ".markdown-alert-title{font-weight:600;color:#4493f8;margin-bottom:4px}"
                 if theme == "dark" else
                 ".markdown-alert{padding:.5rem 1rem;margin-bottom:16px;border-left:.25em solid #0969da}"
                 ".markdown-alert-title{font-weight:600;color:#0969da;margin-bottom:4px}")
    return f"""<!doctype html><html><head><meta charset="utf-8"><base href="{base}">
<style>{css(theme)}
html,body{{margin:0;background:{PAGE_BG[theme]}}}
.frame{{width:896px;margin:24px auto;border:1px solid {'#3d444d' if theme == 'dark' else '#d1d9e0'};border-radius:6px;padding:24px 32px;box-sizing:border-box;background:{PAGE_BG[theme]}}}
.markdown-body{{background:transparent}}
{alert_css}</style></head>
<body><div class="frame"><article class="markdown-body">{body}</article></div></body></html>"""


def screenshot(html_text, out_png):
    tmp = tempfile.mkdtemp(prefix="aw-readme-")
    page = os.path.join(tmp, "readme.html")
    open(page, "w", encoding="utf-8").write(html_text)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile",
                    "--allow-file-access-from-files", "--window-size=960,6000", f"--screenshot={out_png}", "file://" + page],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    im = Image.open(out_png).convert("RGB")
    bg = Image.new("RGB", im.size, im.getpixel((2, im.height - 2)))
    bbox = ImageChops.difference(im, bg).getbbox()
    if bbox:
        im = im.crop((0, 0, im.width, min(im.height, bbox[3] + 24)))
    im.save(out_png, optimize=True)
    shutil.rmtree(tmp, ignore_errors=True)


def check_links(readme):
    text = open(readme, encoding="utf-8").read()
    refs = set(re.findall(r'(?:src|srcset|href)="([^"]+)"', text)) | set(re.findall(r"\]\(([^)\s]+)\)", text))
    ok = True
    for ref in sorted(refs):
        if ref.startswith(("http://", "https://")):
            try:
                req = urllib.request.Request(ref, method="GET", headers={"User-Agent": "readme-link-check"})
                code = urllib.request.urlopen(req, timeout=20).status
            except Exception as e:      # noqa: BLE001
                code = getattr(e, "code", str(e))
            good = code == 200
            print(f"  {'OK ' if good else 'BAD'} {code}  {ref}")
        else:
            path = os.path.normpath(os.path.join(os.path.dirname(readme), ref.split("#")[0]))
            good = os.path.isfile(path) and path.startswith(os.path.dirname(os.path.abspath(readme)))
            print(f"  {'OK ' if good else 'BAD'} file  {ref}")
        ok &= good
    return ok


def main():
    readme = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "profile", "README.md"))
    os.makedirs(OUT, exist_ok=True)
    for theme in ("light", "dark"):
        out = os.path.join(OUT, f"readme-{theme}.png")
        screenshot(render(readme, theme), out)
        print("preview:", os.path.relpath(out, REPO))
    print("links and images:")
    sys.exit(0 if check_links(readme) else 1)


if __name__ == "__main__":
    main()
