"""Render a policy Markdown file to a standalone HTML page.

Usage: python build.py <source.md> <output.html>
Handles the subset the policies use: # headings, - bullets, paragraphs,
**bold**, _italic_, [links](url) and <!-- comments --> (dropped).
"""
import html
import re
import sys

CSS = """body{font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1d2433;
max-width:720px;margin:0 auto;padding:32px 20px 64px}h1{font-size:1.6rem;line-height:1.3}
h2{font-size:1.15rem;margin-top:2rem}a{color:#1F5EFF}li{margin:.25rem 0}"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)_(.+?)_(?!\w)", r"<em>\1</em>", text)
    return text


def render(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    out, title, in_list = [], "Privacy Policy", False
    for block in re.split(r"\n\s*\n", md.strip()):
        lines = [l.strip() for l in block.strip().splitlines() if l.strip()]
        if not lines:
            continue
        if all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
            continue
        m = re.match(r"(#{1,3}) (.*)", lines[0])
        if m and len(lines) == 1:
            level = len(m.group(1))
            if level == 1:
                title = m.group(2)
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            continue
        out.append(f"<p>{inline(' '.join(lines))}</p>")
    body = "\n".join(out)
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head>\n<body>\n{body}\n</body></html>\n")


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8") as f:
        page = render(f.read())
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
