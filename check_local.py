import asyncio, pathlib, subprocess, time, sys
from playwright.async_api import async_playwright

OUT = pathlib.Path("/workspace/browser")
URL_FILE = "file:///workspace/work/jaehu-shop/index.html"


async def open_page(p, width, height, mobile):
    b = await p.chromium.launch()
    ctx = await b.new_context(viewport={"width": width, "height": height}, device_scale_factor=2,
                              is_mobile=mobile, has_touch=mobile, locale="ko-KR")
    pg = await ctx.new_page()
    return b, pg


async def scroll_all(pg):
    await pg.evaluate("""async () => {
        const step = window.innerHeight * 0.8;
        for (let y = 0; y < document.body.scrollHeight; y += step) {
            window.scrollTo(0, y);
            await new Promise(r => setTimeout(r, 120));
        }
        window.scrollTo(0, 0);
        await new Promise(r => setTimeout(r, 400));
    }""")


async def check(p, url, width, height, name, mobile):
    b, pg = await open_page(p, width, height, mobile)
    resp = await pg.goto(url, wait_until="load")
    await pg.wait_for_timeout(1200)
    await scroll_all(pg)
    await pg.wait_for_timeout(2500)
    info = await pg.evaluate("""() => {
        const de = document.documentElement;
        const imgs = [...document.images];
        return {
          status_url: location.href, vw: de.clientWidth, overflow: de.scrollWidth - de.clientWidth,
          h: de.scrollHeight, cards: document.querySelectorAll('.card').length,
          links: document.querySelectorAll('a[href*="link.coupang.com"]').length,
          imgs: imgs.length,
          broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src.slice(-50)),
          noimg: [...document.querySelectorAll('.thumb.noimg')].length,
          count: document.getElementById('countText').textContent,
        };
    }""")
    print(name, info)
    await pg.screenshot(path=str(OUT / f"v2-{name}-top.png"))
    await pg.screenshot(path=str(OUT / f"v2-{name}-full.png"), full_page=True)
    await pg.get_by_role("tab", name="낚시 입문").click()
    await pg.wait_for_timeout(500)
    st = await pg.evaluate("""() => ({vis:[...document.querySelectorAll('.card')].filter(c=>!c.hidden).length, count:document.getElementById('countText').textContent, title:document.getElementById('listTitle').textContent})""")
    print(name, "tab 낚시:", st, "overflow:", await pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth"))
    await pg.screenshot(path=str(OUT / f"v2-{name}-fishing.png"), full_page=False)
    await pg.get_by_role("tab", name="전체").click()
    await pg.fill("#q", "젤리")
    await pg.wait_for_timeout(400)
    print(name, "search 젤리:", await pg.evaluate("""() => ({vis:[...document.querySelectorAll('.card')].filter(c=>!c.hidden).length, count:document.getElementById('countText').textContent})"""))
    await pg.fill("#q", "사육통")
    await pg.wait_for_timeout(400)
    print(name, "search 사육통:", await pg.evaluate("""() => ({vis:[...document.querySelectorAll('.card')].filter(c=>!c.hidden).length})"""))
    await pg.fill("#q", "zzz없음")
    await pg.wait_for_timeout(400)
    print(name, "empty:", await pg.evaluate("""() => ({vis:[...document.querySelectorAll('.card')].filter(c=>!c.hidden).length, empty:document.getElementById('empty').classList.contains('show')})"""))
    await pg.screenshot(path=str(OUT / f"v2-{name}-empty.png"))
    await b.close()


async def main():
    url = sys.argv[1] if len(sys.argv) > 1 else URL_FILE
    async with async_playwright() as p:
        await check(p, url, 390, 844, "mobile", True)
        await check(p, url, 1280, 900, "desktop", False)

asyncio.run(main())
