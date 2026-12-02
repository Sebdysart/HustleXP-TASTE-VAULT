sprite = open('sprite.svg').read()
html = r'''<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>film</title>
<style>
@font-face { font-family: "Geist"; src: url(/lv/geist.woff2) format("woff2"); font-weight: 480 640; }
@font-face { font-family: "Manrope"; src: url(/lv/manrope-variable.ttf) format("truetype"); font-weight: 200 800; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1920px; height: 1080px; overflow: hidden; background: #07060B; color: #F5F4F2; -webkit-font-smoothing: antialiased; }
body { font-family: Manrope, system-ui, sans-serif; font-weight: 500; }
.scene { position: absolute; inset: 0; display: none; }
.hx-sprite { position: absolute; }
/* open */
#clip { position: absolute; inset: 0; width: 1920px; height: 1080px; object-fit: cover; transform-origin: 50% 50%; }
#dim, #black { position: absolute; inset: 0; background: #07060B; opacity: 0; }
#h1 { position: absolute; left: 288px; top: 169px; width: 640px; font-family: Geist, Manrope, system-ui, sans-serif; font-size: 88px; font-weight: 560; letter-spacing: -3.52px; line-height: 88px; color: rgb(245,244,242); transform-origin: 0 0; white-space: nowrap; }
#h1 .w { display: inline-block; }
.hd { background-image: linear-gradient(116deg, #6a3aff 0%, #7242ff 37.7%, #9a37fb 38.3%, #a849fb 73.7%, #e4b2fa 74.3%, #efcbfc 100%); -webkit-background-clip: text; background-clip: text; color: transparent; display: inline-block; padding-right: 6px; }
/* trust */
.h2 { font-family: Geist, Manrope, system-ui, sans-serif; font-weight: 560; color: #F5F4F2; }
#tr-h { position: absolute; left: 0; right: 0; top: 250px; text-align: center; font-size: 76px; letter-spacing: -2.6px; line-height: 1.05; }
#tr-cols { position: absolute; left: 200px; right: 200px; top: 500px; display: grid; grid-template-columns: 1fr 1fr 1fr; }
.col { padding: 0 52px; border-left: 1px solid rgba(255,255,255,0.10); }
.col:first-child { border-left: 0; }
.col svg { width: 60px; height: 60px; display: block; margin-bottom: 30px; --ic-plane: #7d22f7; --ic-line: #e6b6fb; }
.col h3 { font-family: Geist, Manrope, system-ui, sans-serif; font-weight: 560; font-size: 38px; letter-spacing: -0.9px; line-height: 1.1; margin-bottom: 16px; }
.col p { font-size: 23px; line-height: 1.5; color: rgb(209,204,213); }
/* proof */
#pf { position: absolute; left: 0; right: 0; top: 0; bottom: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
#pf-src { display: flex; align-items: center; gap: 14px; font-size: 26px; font-weight: 600; margin-bottom: 52px; }
#pf-src svg { width: 34px; height: 34px; --ic-plane: #7d22f7; --ic-line: #e6b6fb; }
#pf-q { font-family: Geist, Manrope, system-ui, sans-serif; font-weight: 520; font-size: 66px; letter-spacing: -1.6px; line-height: 1.14; max-width: 1500px; }
#pf-q .ln { display: block; }
#pf-by { margin-top: 44px; font-size: 25px; color: rgb(181,175,189); }
/* end */
#end { position: absolute; inset: 0; }
#lock { position: absolute; left: 0; right: 0; top: 250px; display: flex; justify-content: center; align-items: center; gap: 6px; }
#lock img { width: 128px; height: 128px; }
#lock span { font-family: Manrope, system-ui, sans-serif; font-weight: 800; font-size: 92px; letter-spacing: -5px; line-height: 1; color: rgb(247,245,249); }
#end-h { position: absolute; left: 0; right: 0; top: 480px; text-align: center; font-size: 64px; letter-spacing: -2px; }
#end-cta { position: absolute; left: 0; right: 0; top: 618px; display: flex; justify-content: center; align-items: center; gap: 32px; }
.pill { height: 76px; padding: 0 40px; border-radius: 999px; background: rgb(123,26,251); box-shadow: rgba(255,255,255,0.14) 0 1px 0 0 inset; color: #fff; font-size: 27px; font-weight: 600; display: flex; align-items: center; }
.url { font-size: 30px; font-weight: 600; color: #F5F4F2; letter-spacing: -0.3px; }
#end-area { position: absolute; left: 0; right: 0; top: 940px; display: flex; justify-content: center; align-items: center; gap: 12px; font-size: 21px; color: rgb(209,204,213); }
#end-area svg { width: 22px; height: 22px; }
</style></head><body>
''' + sprite + r'''
<div class="scene" id="s-open">
  <img id="clip" alt="">
  <div id="dim"></div>
  <h1 id="h1"><span class="w">Your</span> <span class="w">to-&#8288;do</span> <span class="w">list,</span><br> <span class="hd" id="hd">handled.</span></h1>
  <div id="black"></div>
</div>
<div class="scene" id="s-trust">
  <h2 class="h2" id="tr-h">Checked before it reaches you.</h2>
  <div id="tr-cols">
    <div class="col"><svg aria-hidden="true"><use href="#hx-i-price-24"/></svg><h3>See the price first</h3><p>Each quote shows the scope, the time and the price, HustleXP platform fee included, before you choose.</p></div>
    <div class="col"><svg aria-hidden="true"><use href="#hx-i-insured-24"/></svg><h3>Insured businesses</h3><p>Every business on HustleXP shows proof of insurance.</p></div>
    <div class="col"><svg aria-hidden="true"><use href="#hx-i-reviewed-24"/></svg><h3>Every quote reviewed</h3><p>HustleXP reviews each quote before you see it.</p></div>
  </div>
</div>
<div class="scene" id="s-proof">
  <div id="pf">
    <p id="pf-src"><svg aria-hidden="true"><use href="#hx-i-rec-20"/></svg><span>29 recommendations on Nextdoor</span></p>
    <blockquote id="pf-q"><span class="ln">“The pricing was fair and transparent,</span><span class="ln">and I appreciated how easy</span><span class="ln">the whole process was.”</span></blockquote>
    <p id="pf-by">Julie F., Union Hill</p>
  </div>
</div>
<div class="scene" id="s-end">
  <div id="end">
    <div id="lock"><img src="/assets/hustlexp-mark.png" alt=""><span>HustleXP</span></div>
    <h2 class="h2" id="end-h">Tell us what’s on your list.</h2>
    <div id="end-cta"><span class="pill">Describe your task</span><span class="url">hustlexp.app</span></div>
    <p id="end-area"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 14.5s5-4.6 5-8.3A5 5 0 0 0 3 6.2c0 3.7 5 8.3 5 8.3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="8" cy="6.3" r="1.7" fill="currentColor"/></svg><span>Serving the Eastside: Redmond, Bellevue, Kirkland, Sammamish and Issaquah.</span></p>
  </div>
  <div id="end-black" style="position:absolute;inset:0;background:#000;opacity:0"></div>
</div>
<script src="/lv/film.js"></script>
</body></html>'''
open('film.html', 'w').write(html)
print('ok')
