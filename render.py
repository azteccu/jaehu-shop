import asyncio, pathlib
from playwright.async_api import async_playwright

BASE = pathlib.Path(__file__).resolve().parent

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # OG image 1200x630
        pg = await b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        await pg.goto((BASE / "og.html").as_uri())
        await pg.wait_for_timeout(400)
        await pg.screenshot(path=str(BASE / "og.png"))
        await pg.close()

        # Mobile rendering check 390x844 (iPhone 14 width)
        m = await b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                             is_mobile=True, has_touch=True)
        await m.goto((BASE / "index.html").as_uri())
        await m.wait_for_timeout(500)
        info = await m.evaluate("""() => {
            const de = document.documentElement;
            const cards = [...document.querySelectorAll('.card')].map(c => {
                const r = c.getBoundingClientRect();
                return {t: c.querySelector('h2').textContent.slice(0,20), w: Math.round(r.width), h: Math.round(r.height)};
            });
            const links = [...document.querySelectorAll('a')].map(a => ({href: a.href, w: Math.round(a.getBoundingClientRect().width)}));
            return {vw: de.clientWidth, scrollW: de.scrollWidth, scrollH: de.scrollHeight,
                    cards, links, fonts: getComputedStyle(document.body).fontFamily};
        }""")
        print(info)
        await m.screenshot(path=str(BASE / "mobile-390.png"), full_page=True)
        await m.close()
        await b.close()

asyncio.run(main())
