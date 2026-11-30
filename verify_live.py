import asyncio, sys, pathlib, datetime
from playwright.async_api import async_playwright
from zoneinfo import ZoneInfo

URL = "https://azteccu.github.io/jaehu-shop/"
today = datetime.datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d")
OUT = pathlib.Path(f"/workspace/downloads/jaehu-shop-page-{today}.png")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True,
                                  user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        pg = await ctx.new_page()
        resp = await pg.goto(URL, wait_until="load")
        print("status", resp.status if resp else None, "url", pg.url)
        await pg.wait_for_timeout(800)
        info = await pg.evaluate("""() => {
            const de = document.documentElement;
            const links = [...document.querySelectorAll('a')].map(a => ({text: a.textContent.trim().slice(0,24),
                href: a.href, rel: a.getAttribute('rel'), target: a.getAttribute('target'),
                w: Math.round(a.getBoundingClientRect().width), h: Math.round(a.getBoundingClientRect().height)}));
            const overflow = de.scrollWidth - de.clientWidth;
            const og = document.querySelector('meta[property="og:image"]')?.content;
            return {vw: de.clientWidth, scrollW: de.scrollWidth, scrollH: de.scrollHeight, overflow,
                    cards: document.querySelectorAll('.card').length, links, og,
                    title: document.title, h1: document.querySelector('h1').textContent};
        }""")
        print(info)
        await pg.screenshot(path=str(OUT), full_page=True)
        print("saved", OUT)
        await b.close()

asyncio.run(main())
