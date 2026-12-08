import asyncio, json, sys
from pathlib import Path
from playwright.async_api import async_playwright
SEL = {"site/index.html": ["#categories", "#deals", "#featured", "#why", "#process", "#quality", "#reviews", "#impact", "#sell", ".footer"],
       "site/laptops.html": [".plp", ".grid3 > :nth-child(4)", ".grid3 > :nth-child(7)", ".grid3 > :nth-child(10)", ".cmp-tray", ".pager", ".footer"],
       "site/product.html": [".pdp", ".pdp-tabs", "#specs", "#certification", ".rv", ".eco", ".acc", "[data-similar]", ".footer"]}
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for f, sels in SEL.items():
            pg = await b.new_page(viewport={"width": 1440, "height": 900})
            await pg.goto(Path(f).resolve().as_uri(), wait_until="networkidle")
            await pg.evaluate("document.fonts.ready")
            r = await pg.evaluate("""(sels) => { const o = {}; for (const s of sels) { const e = document.querySelector(s); o[s] = e ? Math.round(e.getBoundingClientRect().top + scrollY) : null; } o.H = document.documentElement.scrollHeight; return o; }""", sels)
            out[f] = r
        await b.close()
    print(json.dumps(out, indent=1))
asyncio.run(main())
