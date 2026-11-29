# by-eye: hero at 1440 with the 1px line (K) vs the 6px violet frame (J), beside the Uber and Airtasker hero refs
import asyncio
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
from common import *
L='/home/claude/vault-new/05-References/landing/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx,pg,errs=await page(b,1440,900,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path=OUT+'frame-line.png')
        await pg.evaluate("document.getElementById('stage').classList.add('frame-violet')"); await pg.wait_for_timeout(300)
        await pg.screenshot(path=OUT+'frame-violet.png'); await b.close()
    ims=[(OUT+'frame-line.png','K: 1px line'),(OUT+'frame-violet.png','J: 6px violet'),(L+'ref-hero-uber-1440.webp','ref uber'),(L+'ref-hero-airtasker-1440.webp','ref airtasker')]
    W=960; tiles=[]
    for f,t in ims:
        im=Image.open(f).convert('RGB'); im=im.resize((W,round(im.height*W/im.width))); im=im.crop((0,0,W,min(im.height,620)))
        c=Image.new('RGB',(W,im.height+26),(40,40,44)); c.paste(im,(0,26)); ImageDraw.Draw(c).text((6,6),t,fill=(240,240,240)); tiles.append(c)
    H=max(t.height for t in tiles); out=Image.new('RGB',(W*2+12,H*2+12),(20,20,20))
    for i,t in enumerate(tiles): out.paste(t,((i%2)*(W+12),(i//2)*(H+12)))
    out.save(OUT+'frame-cmp.png')
asyncio.run(main())
