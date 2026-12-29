"""Makes privacy-policy.html from PRIVACY_POLICY.md:  python make_privacy.py"""
import html, re
from pathlib import Path

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dream Tie privacy policy</title>
<meta name="description" content="Privacy policy for the mobile game Dream Tie by Veldenix (Android and iOS).">
<link rel="icon" href="img/favicon.png">
<style>
@font-face { font-family:Figtree; font-weight:900; src:url(img/figtree-black.woff) format("woff"); font-display:swap; }
:root { color-scheme:light dark; --bg:#f3ebff; --card:#fff; --ink:#2a1540; --soft:#6a5784; --link:#8a1f8f; --line:#e3d4f2; }
@media (prefers-color-scheme:dark) { :root { --bg:#1a0f3c; --card:#261850; --ink:#f4ecff; --soft:#c5b4e6; --link:#ff9fd2; --line:#3f2d73; } }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
main { max-width:780px; margin:0 auto; padding:28px 16px 56px; }
article { background:var(--card); border-radius:26px; padding:clamp(20px,5vw,44px); }
h1, h2, h3 { font-family:Figtree,system-ui,sans-serif; font-weight:900; line-height:1.2; }
h1 { font-size:clamp(28px,5vw,38px); margin:0 0 14px; } h2 { font-size:22px; margin:34px 0 8px; padding-top:22px; border-top:1px solid var(--line); } h3 { font-size:18px; margin:22px 0 6px; }
ul { padding-left:1.3em; } li { margin:5px 0; } a { color:var(--link); overflow-wrap:anywhere; } footer { text-align:center; color:var(--soft); font-size:15px; margin-top:22px; }
</style>
</head>
<body>
<main>
<article>
"""
FOOT = """</article>
<footer><a href="./">Dream Tie</a> &middot; &copy; 2026 Veldenix</footer>
</main>
</body>
</html>
"""

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)

out = []
for block in re.split(r"\n\s*\n", Path("PRIVACY_POLICY.md").read_text(encoding="utf-8").strip()):
    lines = block.splitlines(); mark = re.match(r"(#{1,3}) (.+)", lines[0])
    if mark: n = len(mark[1]); out.append(f"<h{n}>{inline(mark[2])}</h{n}>")
    elif lines[0].startswith("- "): out.append("<ul>\n" + "\n".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "\n</ul>")
    else: out.append("<p>" + "<br>\n".join(inline(l) for l in lines) + "</p>")
Path("privacy-policy.html").write_text(HEAD + "\n".join(out) + "\n" + FOOT, encoding="utf-8", newline="\n")
print(len(out), "blocks")
