# Buyback Device — e-commerce UI/UX redesign (contest entry)

| Folder | What it is |
|---|---|
| `site/` | Responsive HTML/CSS/JS prototype: `index.html` (homepage), `laptops.html` (product listing), `product.html` (configurable product page). Desktop 1440 and mobile 390 from the same code. `?state=mega` opens the mega menu, `laptops.html?state=filters` opens the mobile filter sheet. |
| `site/assets/styles.css` | Design system: tokens, components and layouts (mobile rules at the end). |
| `site/assets/app.js` | Icon sprite, header/footer, catalogue data, configurable cards, live product configurator (₹ en-IN formatting). |
| `site/assets/img/` | Hand-built SVG device library (laptops, phones, tablets, desktops, watches, accessories, parts, gallery views). Regenerate with `python3 tools/devices.py`. |
| `design-system/` | `tokens.json` / `tokens.css` for developer handoff. |
| `boards/`, `entries/` | Presentation boards; `pages/` holds the rendered PNGs. |
| `tools/` | Render helpers (Playwright) used to export every screen. |

Fonts (free, Google Fonts): Plus Jakarta Sans 400–800, Instrument Serif Italic.
