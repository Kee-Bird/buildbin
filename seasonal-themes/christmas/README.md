# Christmas theme

**Status: approved and live (approved by Josh Nov 1, 2026; went live Nov 30, 2026; take down Jan 6, 2027).** Branch christmas-theme-preview was ported onto main.

Planned schedule: put up Nov 30 (the Monday after Thanksgiving, when the Thanksgiving theme comes down); take down **Jan 6** (Josh chose this date).

What it does (all drawings original, all decorations `pointer-events:none` + `aria-hidden`, clipped by the header so no horizontal overflow):
- Slim dismissible "Merry Christmas from BuildBin" banner linking Kids projects, LED & lighting and Robotics (dismissal remembered in localStorage key `bb-xmas-2026-dismissed`; bump the year each season).
- Green/red glow on the navy header, gently falling snow over the header (24 flakes; 12 on phones).
- A string of twinkling inline-SVG Christmas lights along the header bottom.
- Holly sprigs tucked in the header's top corners and flanking the banner text.
- Six baubles hanging on strings from the top of the header that sway gently (two on phones, at the far edges so they never touch the logo).
- Two little decorated Christmas trees in each bottom corner of the header, with twinkling lights, garland and a shining star.
  Tree groups scale with the free space beside the logo: 196×151px on wide desktops (≥1272px), ~132px wide at 1024px, 72×55px at 601–900px and on phones, so they never overlap the logo, tagline, ornaments or holly.
- A little robot in a Santa hat and a penguin in a red scarf waddling along the header bottom (they walk off one side, turn round and come back); 🎄 before section headings.
- prefers-reduced-motion: no animation at all (snow, twinkle, baubles and walkers stand still; the robot and penguin are parked clear of the trees).
- Phones (≤600px): header gets padding-bottom:3.9rem as a walking lane so the characters never cover the tagline. Desktop layout unchanged.

Files: `christmas.css`, `christmas.js` (saved copies here; live copies go in assets/).

## Put up (Nov 30)
1. Take the Thanksgiving theme down first (see seasonal-themes/thanksgiving/README.md): remove the THANKSGIVING THEME lines from every page and delete assets/thanksgiving.css + assets/thanksgiving.js.
2. Copy christmas.css and christmas.js into assets/.
3. On every HTML page (index, sponsor, sponsor-thanks, credits, privacy and all category/*.html; 18 pages):
   - right after `<link rel="stylesheet" href="style.css">` (category pages: `../style.css`):
     `<!-- CHRISTMAS THEME (seasonal): delete from here... --><link rel="stylesheet" href="assets/christmas.css"><!-- ...to here, plus the matching CHRISTMAS THEME script line at the end of the page -->`
   - right before `</body>`:
     `<!-- CHRISTMAS THEME (seasonal): delete this line to remove --><script defer src="assets/christmas.js"></script>`
   Paths are relative: `assets/...` on root pages, `../assets/...` on category/ pages.
   Shortcut: on branch `christmas-theme-preview` each page already has these snippets in place of the Thanksgiving ones, so the snippet swap can be taken from that branch (`git checkout christmas-theme-preview -- '*.html' assets/christmas.css assets/christmas.js seasonal-themes/christmas` then re-check nothing else on main changed in those pages since Nov 1).
4. Banner links go to category/kids.html, category/led-lighting.html and category/robotics.html; confirm they still exist.
5. Before deploying, update the Status line above to say it is approved and live.

## Take down
Delete the CHRISTMAS THEME lines from every page and delete assets/christmas.css and assets/christmas.js.
Check: `grep -rl christmas --include=*.html .` should return nothing outside seasonal-themes/.
