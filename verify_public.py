import asyncio, sys
from playwright.async_api import async_playwright

CH = "https://www.youtube.com/channel/UCoLZ89Qwv_RP8T-9QuLF73Q"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 1280, "height": 860}, locale="ko-KR")
        pg = await ctx.new_page()
        await pg.goto(CH, wait_until="domcontentloaded")
        await pg.wait_for_timeout(3000)
        # consent dialog if any
        for label in ["모두 수락", "Accept all", "동의"]:
            btn = pg.locator(f'button:has-text("{label}")')
            if await btn.count():
                await btn.first.click()
                await pg.wait_for_timeout(1500)
                break
        # open the about dialog
        more = pg.locator('button[aria-label*="설명"]:visible, tp-yt-paper-button#more:visible, #description-container #more')
        clicked = False
        for sel in ['button[aria-label*="설명:"]', '#more', 'yt-formatted-string#more']:
            loc = pg.locator(sel).first
            if await loc.count():
                try:
                    await loc.click(timeout=4000)
                    clicked = True
                    break
                except Exception as e:
                    print("click fail", sel, e)
        print("clicked more:", clicked)
        await pg.wait_for_timeout(2500)
        links = await pg.evaluate("""() => [...document.querySelectorAll('a')]
            .filter(a => a.href.includes('jaehu-shop'))
            .map(a => ({label: a.textContent.trim(), href: a.href}))""")
        print("links found:", links)
        await pg.screenshot(path="/workspace/browser/youtube-jaehu-link-public-signedout.png")
        if links:
            resp = await pg.goto(links[0]["href"], wait_until="load")
            print("landed:", pg.url, resp.status if resp else None, await pg.title())
        await b.close()

asyncio.run(main())
