#!/usr/bin/env python3
"""Write docs/preview/index.html: one self-contained, static snapshot of the
key pages, each in the dark and the light scheme.

Run serve.iyi first (see its header) with a scratch database, then:

    python3 docs/preview/snapshot.py http://127.0.0.1:18081 /tmp/nl-preview-last-mail.html

The pages are fetched from the running server, so the markup is the app's own.
Fonts and images are inlined, scripts are dropped, and forms and links are made
inert, because the snapshot is for looking at, not for using.
"""

import base64
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"
OUT = ROOT / "docs" / "preview" / "index.html"


def fetch(url, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    try:
        with urllib.request.urlopen(url, body) as response:
            return response.read().decode()
    except urllib.error.HTTPError as error:
        return error.read().decode()


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def scoped_css():
    css = (PUBLIC / "site.css").read_text()
    css = re.sub(r"url\(/fonts/([^)]+)\)", lambda m: "url(" + data_uri(PUBLIC / "fonts" / m.group(1), "font/woff2") + ")", css)
    # Each snapshot carries its own scheme, so the tokens hang off the frame
    # instead of the document root, and the frame plays the part of <body>.
    css = css.replace(':root:not([data-theme="light"])', '.frame[data-theme="dark"]')
    css = css.replace(':root[data-theme="light"]', '.frame[data-theme="light"]')
    css = css.replace(":root {", ".frame {")
    css = css.replace("\nbody {", "\n.frame {")
    css = css.replace("position: sticky; top: 0; z-index: 20;", "position: relative; z-index: 20;")
    return css


def page_body(html):
    body = re.search(r"<body[^>]*>(.*)</body>", html, re.S).group(1)
    body = re.sub(r"<script.*?</script>", "", body, flags=re.S)
    body = body.replace('<header class="masthead">', '<header class="masthead" data-js="true">')
    body = re.sub(r'\s(action|method)="[^"]*"', "", body)
    body = re.sub(r'href="/[^"]*"', 'href="#top"', body)
    body = re.sub(r'\s(srcset|fetchpriority|loading|decoding)="[^"]*"', "", body)
    body = re.sub(r'src="/images/mascot-(28|40)\.webp"', 'src="' + MASCOT_SMALL + '"', body)
    body = body.replace('src="/images/mascot-280.webp"', 'src="' + MASCOT_LARGE + '"')
    body = body.replace('<a class="skip" href="#top">Skip to content</a>', "")
    body = body.replace('id="main"', "").replace('id="site-nav"', "").replace('id="subscribe"', "")
    body = re.sub(r'\sid="(email|email-msg|email-hint|issues-title|how-title)"', "", body)
    body = re.sub(r'\s(for|aria-controls|aria-describedby|aria-labelledby)="[^"]*"', "", body)
    return body


MASCOT_SMALL = data_uri(PUBLIC / "images" / "mascot-80.webp", "image/webp")
MASCOT_LARGE = data_uri(PUBLIC / "images" / "mascot-560.webp", "image/webp")


def main():
    base, mail_file = sys.argv[1], sys.argv[2]
    stamp = urllib.parse.quote(str(pathlib.Path(mail_file).stat().st_mtime_ns if pathlib.Path(mail_file).exists() else 0))
    address = f"preview-{stamp[-6:]}@example.test"
    fetch(base + "/subscribe", {"email": address})
    token = re.search(r"/confirm/([A-Za-z0-9_\-]+)", pathlib.Path(mail_file).read_text()).group(1)
    pages = [
        ("home", "Home", fetch(base + "/")),
        ("error", "Home, invalid address", fetch(base + "/subscribe", {"email": "not-an-address"})),
        ("archive", "Archive, no issues yet", fetch(base + "/archive")),
        ("confirm", "Confirm your address", fetch(base + "/confirm/" + token)),
        ("not-found", "Page not found", fetch(base + "/not-here")),
    ]
    frames = []
    index = []
    for key, name, html in pages:
        for scheme in ("dark", "light"):
            anchor = f"{key}-{scheme}"
            index.append(f'<li><a href="#{anchor}">{name} <span>{scheme}</span></a></li>')
            frames.append(
                f'<section class="shot" id="{anchor}" aria-label="{name}, {scheme}">'
                f'<p class="shot__label">{name} <span>{scheme}</span></p>'
                f'<div class="frame" data-theme="{scheme}">{page_body(html)}</div></section>'
            )
    OUT.write_text(TEMPLATE.format(css=scoped_css(), mascot=MASCOT_LARGE, index="".join(index), frames="".join(frames)))
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>the iyi newsletter, in iyi.dev's clothes</title>
<style>
{css}
html, body {{ margin: 0; background: #0a0908; color: #f4f1ee; }}
.deck {{ font-family: "Mona Sans Variable", system-ui, sans-serif; -webkit-font-smoothing: antialiased; }}
.cover {{ box-sizing: border-box; min-height: 630px; display: grid; grid-template-columns: minmax(0, 1fr) auto; align-items: center; gap: 48px; padding: 72px max(32px, (100% - 1120px) / 2) 56px; border-bottom: 1px solid #1e1b19; }}
.cover h1 {{ margin: 0 0 20px; font-size: clamp(44px, 6vw, 76px); font-weight: 700; font-stretch: 106%; letter-spacing: -0.04em; line-height: 1.02; color: #f4f1ee; }}
.cover h1 em {{ font-style: normal; color: #ff6157; }}
.cover p {{ max-width: 600px; margin: 0 0 14px; color: #a49d96; font-size: 19px; line-height: 1.55; }}
.cover img {{ width: clamp(180px, 24vw, 320px); height: auto; display: block; }}
.cover ul {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 28px 0 0; padding: 0; list-style: none; }}
.cover li a {{ display: inline-flex; gap: 6px; padding: 8px 12px; border: 1px solid #66625f; border-radius: 10px; color: #f4f1ee; font-size: 14px; text-decoration: none; }}
.cover li a span {{ color: #837d76; font-family: "JetBrains Mono Variable", ui-monospace, monospace; font-size: 12px; }}
.shot {{ padding: 40px max(16px, (100% - 1240px) / 2) 0; }}
.shot__label {{ margin: 0 0 12px; color: #f4f1ee; font: 600 15px/1.3 "Mona Sans Variable", system-ui, sans-serif; }}
.shot__label span {{ margin-left: 8px; color: #837d76; font: 400 12px "JetBrains Mono Variable", ui-monospace, monospace; }}
.frame {{ margin: 0; background: var(--paper); color: var(--ink); font-family: var(--font-sans); border: 1px solid #66625f; border-radius: 16px; overflow: hidden; }}
.frame .colophon {{ margin-top: 72px; }}
.end {{ padding: 40px 16px 56px; text-align: center; color: #837d76; font: 400 12px "JetBrains Mono Variable", ui-monospace, monospace; }}
@media (max-width: 760px) {{ .cover {{ min-height: 0; gap: 20px; padding: 40px 24px 32px; grid-template-columns: minmax(0, 1fr) 120px; }} .cover h1 {{ font-size: 36px; }} .cover p {{ font-size: 15px; }} .cover img {{ width: 120px; }} .cover ul {{ display: none; }} }}
</style>
</head>
<body class="deck">
<header class="cover" id="top">
  <div>
    <h1>the iyi newsletter, in <em>iyi.dev</em>'s clothes</h1>
    <p>The public pages now use iyi.dev's tokens, Mona Sans and JetBrains Mono, its masthead and footer, and the heart mascot. Dark by default; the switch in the masthead turns on the light scheme and remembers it.</p>
    <p>A static snapshot of the app's own markup. Links and forms are inert.</p>
    <ul>{index}</ul>
  </div>
  <img src="{mascot}" width="320" height="302" alt="The iyi mascot: a smiling red heart with yellow gloves, waving">
</header>
{frames}
<p class="end">iyilang/newsletter, docs/preview/index.html</p>
</body>
</html>
"""


if __name__ == "__main__":
    main()
