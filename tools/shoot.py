"""Playwright screenshot helper.
usage: python shoot.py <html> <out.png> [--w 1440] [--h 900] [--dpr 2] [--full] [--scroll SELECTOR] [--offset 0] [--hash state]
"""
import argparse, asyncio, json, sys
from pathlib import Path
from playwright.async_api import async_playwright

async def shoot(jobs):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files", "--hide-scrollbars"])
        for j in jobs:
            ctx = await b.new_context(viewport={"width": j.get("w", 1440), "height": j.get("h", 900)},
                                      device_scale_factor=j.get("dpr", 2))
            pg = await ctx.new_page()
            url = Path(j["html"]).resolve().as_uri() + (j.get("query") or "")
            await pg.goto(url, wait_until="networkidle")
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(j.get("wait", 400))
            if j.get("scroll"):
                await pg.evaluate("""([sel, off]) => { const el = document.querySelector(sel);
                    const y = el.getBoundingClientRect().top + window.scrollY - off; window.scrollTo(0, y); }""",
                                  [j["scroll"], j.get("offset", 0)])
                await pg.wait_for_timeout(250)
            if j.get("clip"):
                c = j["clip"]
                await pg.screenshot(path=j["out"], clip={"x": c[0], "y": c[1], "width": c[2], "height": c[3]}, full_page=True)
            else:
                await pg.screenshot(path=j["out"], full_page=bool(j.get("full")))
            h = await pg.evaluate("document.documentElement.scrollHeight")
            print(f"{j['out']}  (page height {h})")
            await ctx.close()
        await b.close()

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1].endswith(".json"):
        jobs = json.load(open(sys.argv[1]))
    else:
        ap = argparse.ArgumentParser()
        ap.add_argument("html"); ap.add_argument("out")
        ap.add_argument("--w", type=int, default=1440); ap.add_argument("--h", type=int, default=900)
        ap.add_argument("--dpr", type=float, default=2); ap.add_argument("--full", action="store_true")
        ap.add_argument("--scroll"); ap.add_argument("--offset", type=int, default=0); ap.add_argument("--query")
        a = ap.parse_args()
        jobs = [{"html": a.html, "out": a.out, "w": a.w, "h": a.h, "dpr": a.dpr, "full": a.full, "scroll": a.scroll,
                 "offset": a.offset, "query": a.query}]
    asyncio.run(shoot(jobs))
