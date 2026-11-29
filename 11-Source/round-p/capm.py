# open states: Services menu (1440), phone menu (390), the input's focus list (1440, 390), FAQ mid-open
import asyncio
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx,pg,errs=await page(b,1440,900,1); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(900)
        await pg.hover('[data-menu-btn][href="#services"]'); await pg.wait_for_timeout(450)
        await pg.screenshot(path=OUT+'menu-1440.png')
        await pg.mouse.move(700,860); await pg.wait_for_timeout(500)
        print('menu closes on leave', await pg.evaluate("document.querySelector('#svc-menu').hidden"))
        # keyboard: tab to Services, Enter opens, Tab into panel, Escape closes and focus returns
        await pg.focus('.brand'); await pg.keyboard.press('Tab'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(300)
        await pg.keyboard.press('Tab'); await pg.wait_for_timeout(100)
        f1=await pg.evaluate("[document.activeElement.textContent.trim().slice(0,20), getComputedStyle(document.activeElement).outlineStyle, getComputedStyle(document.activeElement).outlineColor]")
        await pg.screenshot(path=OUT+'menu-focus-1440.png', clip={'x':0,'y':0,'width':1000,'height':480})
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        f2=await pg.evaluate("[document.activeElement.textContent.trim().slice(0,12), document.querySelector('#svc-menu').hidden]")
        print('kbd menu', f1, 'after Escape', f2)
        await pg.click('#hx-ask'); await pg.wait_for_timeout(400)
        await pg.keyboard.press('ArrowDown'); await pg.keyboard.press('ArrowDown'); await pg.wait_for_timeout(100)
        await pg.screenshot(path=OUT+'focuslist-1440.png')
        await pg.keyboard.press('Enter'); await pg.wait_for_timeout(300)
        print('picked', await pg.evaluate("[document.querySelector('#hx-ask').value, document.querySelector('#hx-composer').value, document.querySelector('#ask-ex').hidden]"), 'errs', errs)
        await ctx.close()
        ctx,pg,errs=await page(b,390,844,2); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(900)
        await pg.click('.m-menu-btn'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT+'menu-390.png')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        print('390 esc', await pg.evaluate("[document.activeElement.className, document.querySelector('#m-sheet').hidden]"))
        await pg.click('#hx-ask'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT+'focuslist-390.png')
        print('errs',errs); await ctx.close(); await b.close()
asyncio.run(main())
