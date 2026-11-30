import asyncio, pathlib, datetime
from playwright.async_api import async_playwright

URL = "https://azteccu.github.io/jaehu-shop/"
today = datetime.datetime.now().strftime("%Y-%m-%d")
DL = pathlib.Path("/workspace/downloads")


async def scroll_all(pg):
    await pg.evaluate("""async () => {
        const step = window.innerHeight * 0.8;
        for (let y = 0; y < document.body.scrollHeight; y += step) {
            window.scrollTo(0, y);
            await new Promise(r => setTimeout(r, 150));
        }
        window.scrollTo(0, 0);
        await new Promise(r => setTimeout(r, 500));
    }""")


async def run(p, width, height, mobile, tag):
    b = await p.chromium.launch()
    ctx = await b.new_context(viewport={"width": width, "height": height}, device_scale_factor=2,
                              is_mobile=mobile, has_touch=mobile, locale="ko-KR")
    pg = await ctx.new_page()
    resp = await pg.goto(URL, wait_until="load")
    await pg.wait_for_timeout(1500)
    await scroll_all(pg)
    await pg.wait_for_timeout(3000)
    info = await pg.evaluate("""() => {
        const de = document.documentElement;
        const links = [...document.querySelectorAll('a[href*="link.coupang.com"]')].map(a => a.href);
        const imgs = [...document.images];
        return {
          status_url: location.href, http_title: document.title,
          vw: de.clientWidth, overflow: de.scrollWidth - de.clientWidth, pageH: de.scrollHeight,
          cards: document.querySelectorAll('.card').length,
          unique_links: [...new Set(links)].length,
          rel_ok: [...document.querySelectorAll('a[href*="link.coupang.com"]')].every(a => a.rel.includes('sponsored')),
          imgs: imgs.length,
          broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).length,
          placeholder: document.querySelectorAll('.thumb.noimg').length,
          h1: document.querySelector('h1').innerText.replace(/\\n/g, ' '),
        };
    }""")
    info["http_status"] = resp.status if resp else None
    print(tag, info)
    await pg.screenshot(path=str(DL / f"jaehu-shop-v2-{tag}-{today}.png"), full_page=True)
    # filter 탭 검증
    await pg.get_by_role("tab", name="곤충 사육").click()
    await pg.wait_for_timeout(500)
    print(tag, "곤충 사육 탭:", await pg.evaluate("""() => ({vis:[...document.querySelectorAll('.card')].filter(c=>!c.hidden).length, overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth})"""))
    await pg.screenshot(path=str(DL / f"jaehu-shop-v2-{tag}-sale-{today}.png"))
    await b.close()
    return info


async def main():
    async with async_playwright() as p:
        m = await run(p, 390, 844, True, "mobile")
        d = await run(p, 1440, 900, False, "desktop")
        print("SUMMARY", {"mobile": m, "desktop": d})

asyncio.run(main())
