#!/usr/bin/env python3
"""Generate crawlable share pages and Open Graph images for every project.

Reads data/projects.json and writes, without modifying the JSON:

  p/<N>.html              project page (N is the array index, same as #p-N)
  assets/og/<N>.jpg       1200x630 preview image, padded from the thumb
  sitemap.xml             project URLs added or refreshed

Run from anywhere:

  python3 generate_share_pages.py

Requires Pillow. Do not run build.py for this; build.py overwrites the JSON.
"""

import html
import json
import re
import sys
import urllib.parse
from datetime import date
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow is required: python3 -m pip install Pillow")

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "projects.json"
PAGES = ROOT / "p"
OG_DIR = ROOT / "assets" / "og"
SITEMAP = ROOT / "sitemap.xml"
SITE = "https://buildbin.dev"
TAG = "buildbin-20"
OG_W, OG_H = 1200, 630
# Site header navy. Used when a thumb's edges are not a flat color.
BRAND = (15, 23, 42)
RESAMPLE = getattr(getattr(Image, "Resampling", Image), "LANCZOS")
PROJECT_URL = re.compile(
    r"<url><loc>https://buildbin\.dev/p/\d+\.html</loc><lastmod>[^<]*</lastmod></url>"
)
MAX_DESC = 200


def esc(value):
    return html.escape("" if value is None else str(value), quote=True)


def amz(name):
    q = re.sub(r"\s*\([^)]*\)", "", name).strip() or name
    return "https://www.amazon.com/s?k=" + urllib.parse.quote_plus(q) + "&tag=" + TAG


def is_illustration(project):
    if project.get("thumb_illustrated"):
        return True
    return str(project.get("thumb_license") or "").startswith("Illustration")


def meta_description(project):
    text = " ".join((project.get("description") or "").split())
    match = re.match(r"^.*?[.!?](?:\s|$)", text)
    sentence = match.group(0).strip() if match else text
    facts = (
        f"{project.get('difficulty', '')} · about ${project.get('est_cost_usd', '')} · "
        f"{project.get('time', '')}."
    )
    room = MAX_DESC - len(facts) - 1
    if room < 40:
        return facts[:MAX_DESC]
    if len(sentence) > room:
        sentence = sentence[: room - 1].rsplit(" ", 1)[0].rstrip(".,;:") + "…"
    desc = f"{sentence} {facts}".strip()
    if len(desc) > MAX_DESC:
        desc = desc[: MAX_DESC - 1].rsplit(" ", 1)[0] + "…"
    return desc


def image_alt(project):
    kind = "illustration" if is_illustration(project) else "project photo"
    return f"{project.get('title', 'Project')} {kind}"


def pad_color(im):
    rgb = im.convert("RGB")
    w, h = rgb.size
    points = [
        (0, 0),
        (w - 1, 0),
        (0, h - 1),
        (w - 1, h - 1),
        (w // 2, 0),
        (w // 2, h - 1),
        (0, h // 2),
        (w - 1, h // 2),
    ]
    samples = [rgb.getpixel(p)[:3] for p in points]
    spread = max(max(s[i] for s in samples) - min(s[i] for s in samples) for i in range(3))
    if spread <= 28:
        n = len(samples)
        return tuple(sum(s[i] for s in samples) // n for i in range(3))
    return BRAND


def make_og(src, dest):
    """Fit the thumb inside 1200x630. Never stretch. Pad with the edge color or brand navy."""
    im = ImageOps.exif_transpose(Image.open(src))
    color = pad_color(im)
    if im.mode == "RGBA":
        base = Image.new("RGB", im.size, color)
        base.paste(im, mask=im.split()[-1])
        im = base
    else:
        im = im.convert("RGB")
    scale = min(OG_W / im.width, OG_H / im.height)
    nw = min(OG_W, max(1, round(im.width * scale)))
    nh = min(OG_H, max(1, round(im.height * scale)))
    resized = im.resize((nw, nh), RESAMPLE)
    canvas = Image.new("RGB", (OG_W, OG_H), color)
    canvas.paste(resized, ((OG_W - nw) // 2, (OG_H - nh) // 2))
    dest.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dest, "JPEG", quality=85, optimize=True, progressive=True, subsampling=0)
    saved = Image.open(dest)
    if saved.size != (OG_W, OG_H):
        raise SystemExit(f"{dest} is {saved.size}, expected {(OG_W, OG_H)}")


def part_html(part):
    if isinstance(part, str):
        name, url = part, amz(part)
    else:
        name = (part or {}).get("name") or ""
        url = (part or {}).get("url") or amz(name)
    return (
        f'<li><a href="{esc(url)}" target="_blank" rel="sponsored nofollow noopener">{esc(name)}</a></li>'
    )


def tool_html(tool):
    if isinstance(tool, str):
        return esc(tool)
    name = (tool or {}).get("name") or ""
    url = (tool or {}).get("url")
    if not url:
        return esc(name)
    return (
        f'<a class="tool" href="{esc(url)}" target="_blank" rel="sponsored nofollow noopener">{esc(name)}</a>'
    )


def credit_html(project):
    author = project.get("thumb_author") or ""
    license_name = project.get("thumb_license") or ""
    license_url = project.get("thumb_license_url") or ""
    source = project.get("thumb_credit") or ""
    if is_illustration(project):
        who = author or "BuildBin"
        text = f"Illustration by {esc(who)}."
    else:
        bits = [f"Photo by {esc(author)}" if author else "Photo"]
        if license_name and license_url:
            bits.append(
                f'<a href="{esc(license_url)}" target="_blank" rel="noopener license">{esc(license_name)}</a>'
            )
        elif license_name:
            bits.append(esc(license_name))
        if source:
            bits.append(f'<a href="{esc(source)}" target="_blank" rel="noopener">Source</a>')
        text = " · ".join(bits) + "."
    return text + ' <a href="../credits.html">Image credits</a>'


def learn_html(project):
    ref = project.get("reference") or ""
    url = project.get("reference_url") or ""
    if url.startswith("http"):
        label = f"Build guide: {ref} ↗" if ref else url
        return f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a>'
    return esc(ref)


def related_html(index, project, projects):
    cats = set(project.get("categories") or [])
    boards = set(project.get("boards") or []) - {"none"}
    n = len(projects)
    ranked = []
    for j, other in enumerate(projects):
        if j == index:
            continue
        shared_cats = len(cats & set(other.get("categories") or []))
        shared_boards = len(boards & set(other.get("boards") or []))
        if not shared_cats and not shared_boards:
            continue
        score = 2 * shared_cats + 2 * bool(shared_boards)
        # Rotate through the catalog to spread incoming links across projects.
        ranked.append((-score, (j - index) % n, j))
    ranked.sort()
    if not ranked:
        return ""
    items = "\n".join(
        f'<li><a href="{j}.html">{esc(projects[j].get("title", "Project"))}</a></li>'
        for _, _, j in ranked[:4]
    )
    return '<h3>Related projects</h3>\n<ul>\n' + items + '\n</ul>\n'


def render_page(index, project, boards, categories, projects=None):
    title = project.get("title") or f"Project {index}"
    page_title = f"{title} | BuildBin"
    description = meta_description(project)
    canonical = f"{SITE}/p/{index}.html"
    image = f"{SITE}/assets/og/{index}.jpg"
    alt = image_alt(project)
    full = " ".join((project.get("description") or "").split())
    board_names = ", ".join(esc(boards.get(b, b)) for b in project.get("boards") or [])
    cats = project.get("categories") or []
    goal_names = ", ".join(
        f'<a href="../category/{esc(c)}.html">{esc(categories.get(c, c))}</a>'
        if (ROOT / "category" / f"{c}.html").is_file()
        else esc(categories.get(c, c))
        for c in cats
    )
    crumb_cat = next((c for c in cats if (ROOT / "category" / f"{c}.html").is_file()), None)
    parts = "\n".join(part_html(part) for part in project.get("parts") or [])
    tools = project.get("tools") or []
    tools_html = ", ".join(tool_html(tool) for tool in tools)
    kids = "kids" in (project.get("categories") or [])
    notice = (
        '<aside class="notice"><b>Projects for kids to build with an adult.</b> '
        "Adult supervision required. Keep coin cell batteries away from young children, "
        "since they're dangerous if swallowed.</aside>\n"
        if kids
        else ""
    )
    ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "BuildBin", "item": SITE + "/"},
        ],
    }
    if crumb_cat:
        ld["itemListElement"].append(
            {"@type": "ListItem", "position": 2, "name": categories.get(crumb_cat, crumb_cat),
             "item": f"{SITE}/category/{crumb_cat}.html"}
        )
    ld["itemListElement"].append(
        {"@type": "ListItem", "position": len(ld["itemListElement"]) + 1, "name": title, "item": canonical}
    )
    ld_json = json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c")
    project_ld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": title,
        "description": description,
        "url": canonical,
        "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "name": "BuildBin", "url": SITE + "/"},
        "primaryImageOfPage": {"@type": "ImageObject", "url": image, "width": OG_W, "height": OG_H},
        "about": {
            "@type": "CreativeWork",
            "name": title,
            "description": full,
            "genre": "DIY maker project",
            "keywords": [categories.get(c, c) for c in cats]
            + [boards.get(b, b) for b in project.get("boards") or [] if b != "none"],
        },
    }
    project_ld_json = json.dumps(project_ld, ensure_ascii=False).replace("<", chr(92) + "u003c")
    tools_block = f'<p class="small"><b>Tools:</b> {tools_html}</p>\n' if tools else ""
    learn = learn_html(project)
    learn_block = f'<p class="small"><b>Learn more:</b> {learn}</p>\n' if learn else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(page_title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(page_title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{image}">
<meta property="og:image:secure_url" content="{image}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(page_title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{esc(alt)}">
<link rel="stylesheet" href="../style.css">
<script type="application/ld+json">{ld_json}</script>
<script type="application/ld+json">{project_ld_json}</script>
<link rel="icon" href="../favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="../favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="../apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
</head>
<body>
<!-- Generated by generate_share_pages.py from data/projects.json. Do not edit by hand. -->
<header><div class="wrap"><h1 class="logo"><a href="../index.html" class="brand"><picture><source srcset="../assets/buildbin-logo-lockup.webp" type="image/webp"><img class="banner sm logo-lockup" src="../assets/buildbin-logo-lockup.png" alt="BuildBin" width="1450" height="422"></picture></a></h1><p><a href="/#p-{index}">All projects</a> · <a href="../sponsor.html">Sponsor BuildBin</a></p></div></header>
<main>
<p class="crumb"><a href="/#p-{index}">← All projects</a></p>
{notice}<article class="card project-sheet">
<img class="thumb" src="../assets/thumbs/{index}.webp" alt="{esc(alt)}" width="640" height="400">
<h2>{esc(title)}</h2>
<p>{esc(full)}</p>
<div class="tags"><span class="t {esc(project.get('difficulty', ''))}">{esc(project.get('difficulty', ''))}</span><span class="t">~${esc(project.get('est_cost_usd', ''))} (approx. estimate)</span><span class="t">⏱ {esc(project.get('time', ''))}</span></div>
<p class="small"><b>Boards:</b> {board_names}</p>
<p class="small"><b>Goals:</b> {goal_names}</p>
<h3>Parts</h3>
<ul>
{parts}
</ul>
<p class="aff">Part and tool links are Amazon searches. As an Amazon Associate, BuildBin earns from qualifying purchases.</p>
{tools_block}{learn_block}{related_html(index, project, projects or [])}<p class="small"><b>Image:</b> {credit_html(project)}</p>
</article>
<p class="small">Costs are rough estimates in USD and change often. Check current prices before you buy. Parts links are Amazon affiliate links: as an Amazon Associate, BuildBin earns from qualifying purchases, at no extra cost to you.</p>
</main>
<footer>© 2026 BuildBin · <a href="../sponsor.html">Sponsor BuildBin</a> · <a href="../credits.html">Photo credits</a> · <a href="../privacy.html">Privacy</a><br>As an Amazon Associate, BuildBin earns from qualifying purchases.<p class="fine">Build at your own risk. Soldering, lithium/LiPo batteries and mains wiring can cause burns, fire or shock. Follow the linked guide's safety steps and never work on mains voltage unless qualified.</p><p class="fine">Brand names are trademarks of their owners. Not affiliated with or endorsed by them.</p></footer>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
"""


def update_sitemap(count, today):
    text = SITEMAP.read_text(encoding="utf-8")
    text = PROJECT_URL.sub("", text)
    block = "".join(
        f"<url><loc>{SITE}/p/{i}.html</loc><lastmod>{today}</lastmod></url>" for i in range(count)
    )
    if "</urlset>" not in text:
        raise SystemExit("sitemap.xml is missing </urlset>")
    text = text.replace("</urlset>", block + "</urlset>")
    SITEMAP.write_text(text, encoding="utf-8")


def remove_stale(directory, suffix, count):
    if not directory.is_dir():
        return
    for path in directory.glob("*" + suffix):
        if not path.stem.isdigit() or int(path.stem) >= count:
            path.unlink()


def update_listing_pages(projects, categories):
    """Put crawlable project links in listing HTML; app.js replaces them with interactive cards."""
    pages = [(ROOT / "index.html", None, "")]
    for cat in categories:
        path = ROOT / "category" / f"{cat}.html"
        if path.is_file():
            pages.append((path, cat, "../"))
    changed = []
    pattern = re.compile(
        r'<section id="results">(?:<!-- static-project-links -->.*?<!-- /static-project-links -->)?</section>',
        re.S,
    )
    for path, cat, root in pages:
        text = path.read_text(encoding="utf-8")
        heading = f"{categories.get(cat, cat)}: browse projects" if cat else "Browse all projects"
        items = "\n".join(
            f'<li><a href="{root}p/{i}.html">{esc(project.get("title", "Project"))}</a></li>'
            for i, project in reversed(list(enumerate(projects)))
            if cat is None or cat in (project.get("categories") or [])
        )
        block = (
            '<section id="results"><!-- static-project-links -->'
            f'<div class="static-project-links"><h2>{esc(heading)}</h2><ul>\n{items}\n</ul></div>'
            '<!-- /static-project-links --></section>'
        )
        new, count = pattern.subn(lambda _: block, text)
        if count != 1:
            raise SystemExit(f"Expected one results section in {path}, found {count}")
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed.append(path)
    if changed:
        sitemap = SITEMAP.read_text(encoding="utf-8")
        today = date.today().isoformat()
        for path in changed:
            rel = path.relative_to(ROOT).as_posix()
            url = SITE + "/" if rel == "index.html" else f"{SITE}/{rel}"
            sitemap = re.sub(
                r"(<url><loc>" + re.escape(url) + r"</loc><lastmod>)[^<]*(</lastmod></url>)",
                lambda m: m.group(1) + today + m.group(2),
                sitemap,
            )
        SITEMAP.write_text(sitemap, encoding="utf-8")


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    projects = data["projects"]
    boards = data.get("boards") or {}
    categories = data.get("categories") or {}
    PAGES.mkdir(parents=True, exist_ok=True)
    OG_DIR.mkdir(parents=True, exist_ok=True)
    for index, project in enumerate(projects):
        thumb = ROOT / (project.get("thumb") or f"assets/thumbs/{index}.webp")
        if not thumb.is_file():
            raise SystemExit(f"missing thumb for project {index} ({project.get('title')}): {thumb}")
        make_og(thumb, OG_DIR / f"{index}.jpg")
        (PAGES / f"{index}.html").write_text(
            render_page(index, project, boards, categories, projects), encoding="utf-8"
        )
    remove_stale(PAGES, ".html", len(projects))
    remove_stale(OG_DIR, ".jpg", len(projects))
    update_sitemap(len(projects), date.today().isoformat())
    update_listing_pages(projects, categories)
    print(f"Wrote {len(projects)} pages in p/ and {len(projects)} images in assets/og/ ({OG_W}x{OG_H}).")
    print(f"URL pattern: {SITE}/p/<N>.html")
    print(f"Example: {SITE}/p/46.html")


if __name__ == "__main__":
    main()
