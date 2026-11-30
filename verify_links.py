import asyncio
from playwright.async_api import async_playwright

LINKS = [
    ("사육통", "https://link.coupang.com/a/i5z1jqzg6e", "9638732582"),
    ("먹이 핀셋", "https://link.coupang.com/a/i5z3RqVC6C", "7118987897"),
    ("분무기", "https://link.coupang.com/a/i5z52sr2w8", "7414823642"),
    ("온습도계", "https://link.coupang.com/a/i5z7T9G8Bw", "9145968751"),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, url, pid in LINKS:
            ctx = await b.new_context(viewport={"width": 412, "height": 900}, locale="ko-KR",
                                      is_mobile=True, has_touch=True,
                                      user_agent="Mozilla/5.0 (Linux; Android 13; SM-S918N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36")
            pg = await ctx.new_page()
            r = await pg.goto(url, wait_until="domcontentloaded", timeout=45000)
            await pg.wait_for_timeout(1200)
            first = (pg.url, r.status if r else None, (await pg.title())[:40])
            hrefs = await pg.evaluate("""() => [...document.querySelectorAll('a,button')]
                 .map(e => (e.href || '') + ' ' + (e.textContent||'').trim()).filter(t => t.includes('모바일 웹') || t.includes('productId') || t.includes('coupang.com/vp')).slice(0,3)""")
            print(name, "| deeplink:", first, "| options:", hrefs)
            # try to continue to the mobile web product page
            try:
                await pg.get_by_text("모바일 웹으로 보기").first.click(timeout=5000)
                await pg.wait_for_timeout(4000)
            except Exception as e:
                print(name, "click skip:", type(e).__name__)
            print(name, "| final:", pg.url[:120], "| title:", (await pg.title())[:80], "| pid in url:", pid in pg.url)
            await pg.screenshot(path=f"/workspace/browser/coupang-{pid}.png")
            await ctx.close()
        await b.close()

asyncio.run(main())
