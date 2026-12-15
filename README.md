# BuildBin (working name) v1
Static site. Edit data/projects.json to add projects. Run `python3 build.py` only to regenerate the seed data (it overwrites the JSON file).
Replace https://buildbin.dev/ in the HTML, sitemap.xml, and robots.txt once you have a domain.
Run locally: python3 -m http.server 8080

## Shareable project URLs
Each project has a stable page at `/p/<N>.html`, for example [https://buildbin.dev/p/46.html](https://buildbin.dev/p/46.html). `<N>` is the project's index in the `projects` array in `data/projects.json` (the same number as the homepage anchor `#p-N` and the thumb `assets/thumbs/<N>.webp`).

The page sets `og:image` and `twitter:image` to `https://buildbin.dev/assets/og/<N>.jpg` (1200×630 JPEG, padded from the thumb without stretching) and `twitter:card` to `summary_large_image`, with a project-specific title and description. Illustrations stay labeled as illustrations.

## Share pages (daily-ops)
After adding a project (and its thumb) to `data/projects.json`, regenerate the share pages, Open Graph images, and sitemap entries. This does not modify the JSON:

```
python3 generate_share_pages.py
```

Requires Pillow (`python3 -m pip install Pillow`). Do not run `python3 build.py` for this; `build.py` overwrites `data/projects.json`.

## Affiliate links (daily-ops convention)
Every part in data/projects.json is an object `{"name": "...", "url": "..."}`. The url is an Amazon **search** link (never a made-up ASIN):
`https://www.amazon.com/s?k=<url-encoded part name, parenthetical text removed>&tag=buildbin-20`
When you add projects, use this same format. If a part is still a plain string, app.js builds the same tagged search link automatically.
Keep the disclosure "As an Amazon Associate, BuildBin earns from qualifying purchases." in every page footer and under parts lists.
Note: the Associates account is under review and needs qualifying sales within 180 days.
