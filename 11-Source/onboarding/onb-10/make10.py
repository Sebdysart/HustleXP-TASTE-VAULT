import pathlib
here = pathlib.Path(__file__).parent
s = (here / 'proto9.src.html').read_text()
def R(a, b, n=1):
    global s
    assert a in s, a[:80]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
R('Onb-9', 'Onb-10', 0)
TEX = '''<style id="tex">
/* Onb-10 textures: charcoal top, a white sheet for every question, grey fills, no outlines, one dark pill */
html.va { --tink: #F5F5F7; --tmut: #B4B4BA; } html.vb { --tink: #111114; --tmut: #5E5E64; }
html.va #bg { background: radial-gradient(120% 60% at 20% 0%, #25292D 0%, #141618 58%, #0E0F11 100%); }
html.vb #bg { background: #ECECEF; }
.sb { color: var(--tink); z-index: 11; } .hi { background: #111114; z-index: 11; }
#sheet, .pane { --ink: #111114; --mut: #5E5E64; --dim: #6A6A70; --surf: #F2F2F4; --opt: #F3F3F5; --line: transparent; color: var(--ink); }
#sheet { position: absolute; left: 0; right: 0; bottom: 0; background: #fff; border-radius: 30px 30px 0 0; z-index: 4; transition: top 560ms cubic-bezier(0.2,0,0,1); }
#sheet::before { content: ''; position: absolute; top: 9px; left: 50%; width: 38px; height: 5px; margin-left: -19px; border-radius: 3px; background: #D6D6DB; }
html.va #sheet { box-shadow: 0 -12px 40px rgba(0,0,0,0.35); } html.vb #sheet { box-shadow: 0 -8px 30px rgba(20,20,30,0.08); }
.pane { padding-top: 34px; z-index: 6; }
.h1 { font-size: 30px; line-height: 35px; font-weight: 700; letter-spacing: -0.035em; } .h2 { font-size: 26px; line-height: 31px; font-weight: 700; letter-spacing: -0.03em; }
.sub { margin-top: 8px; }
.field { background: #F2F2F4; box-shadow: none; border-radius: 16px; }
.opt { background: #F3F3F5; box-shadow: none; border-radius: 16px; }
.opt .r { box-shadow: inset 0 0 0 1.5px #C4C4CA; }
.opt.on { background: #111114; color: #fff; box-shadow: none; } .opt.on svg { color: #fff; }
.opt.on .r { background: #fff; box-shadow: none; position: relative; }
.opt.on .r::after { content: ''; position: absolute; left: 7px; top: 4px; width: 5px; height: 10px; border: solid #111114; border-width: 0 2px 2px 0; transform: rotate(45deg); }
.chip { background: #F3F3F5; box-shadow: none; } .chip svg { color: #111114; } .chip.on { background: #111114; color: #fff; box-shadow: none; } .chip.on svg { color: #fff; }
.link, html.va .link { color: #111114; background: #F2F2F4; border-radius: 22px; padding: 0 18px; align-self: center; width: max-content; margin-left: auto; margin-right: auto; font-weight: 600; }
.tile { background: #F2F2F4; box-shadow: none; } .tile.add { box-shadow: inset 0 0 0 1.5px #CFCFD4; color: #5E5E64; }
.sug { box-shadow: inset 0 0 0 1px #E6E6EA; } .sug svg { stroke: #111114; }
.box { background: #F2F2F4; box-shadow: none; } .box.cur { box-shadow: inset 0 0 0 2px #111114; }
.caret { background: #111114; }
.pill, html.va .pill, html.vb .pill { background: #111114; color: #fff; box-shadow: none; }
.pill.off { opacity: 1; background: #E9E9EC; color: #8C8C92; }
.foot b { color: #111114; }
.back { background: rgba(255,255,255,0.1); color: var(--tink); box-shadow: none; } html.vb .back { background: #fff; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
.stepl { color: var(--tmut); }
.dash i { background: color-mix(in srgb, var(--tink) 22%, transparent); } .dash i.on { background: var(--tink); }
#status { color: var(--tmut); z-index: 6; }
#footfx { z-index: 5; } .top { z-index: 7; } #dim { z-index: 8; } #engine { z-index: 9; } #end { z-index: 10; } #segp { z-index: 11; }
.help { color: #111114; }
</style>
</head>'''
R('</style></head>', '</style>\n' + TEX.replace('</head>', '') + '</head>')
R('<div id="bg"></div>', '<div id="bg"></div>\n  <div id="sheet"></div>')
R('<button data-v="a">A · Dark</button><button data-v="b">B · Light</button>', '<button data-v="a">A · Dark top</button><button data-v="b">B · Light top</button>')
# orb 20% smaller, a shorter top area
R("const WT = () => Hd < 760 ? Hd * 0.22 : Math.min(260, Hd * 0.3);", "const WT = () => Hd < 760 ? Hd * 0.22 : Math.min(236, Hd * 0.28);")
R("const paneTop = () => topY() + Math.min(250, Hd * 0.3);", "const TOPH = () => Math.min(210, Hd * 0.26);\nconst paneTop = () => topY() + TOPH();")
R("if (screen === 'welcome') return { y: topY() + WT() / 2 + 4, d: Math.min(176, WT() - 44) };", "if (screen === 'welcome') return { y: topY() + WT() / 2 - 6, d: Math.min(141, (WT() - 44) * 0.8) };")
R("if (screen === 'verify') return { y: Hd * 0.42, d: 170 };", "if (screen === 'verify') return { y: Hd * 0.42, d: 136 };")
R("return { y: t + Math.min(250, Hd * 0.3) * 0.5, d: 150 };", "return { y: t + TOPH() * 0.5 - 6, d: 120 };")
R("function place(snap) { const g = orbTarget();", "function place(snap) { $('sheet').style.top = (screen === 'verify' ? Hd + 40 : screen === 'welcome' ? topY() + WT() : paneTop()) + 'px'; const g = orbTarget();")
R("$('status').style.top = Hd * 0.42 + 120 + 'px';", "$('status').style.top = Hd * 0.42 + 100 + 'px';")
(here / 'proto10.src.html').write_text(s)
print('ok')

# ---- C: full dark mode (dark top and a dark sheet) ----
s = (here / 'proto10.src.html').read_text()
DARK = '''<style id="dark">
html.vc #sheet, html.vc .pane { --ink: #F5F5F7; --mut: #A4A4AA; --dim: #9C9CA2; --surf: #25282C; --opt: #222529; color: var(--ink); }
html.vc #sheet { background: #17191C; box-shadow: 0 -12px 40px rgba(0,0,0,0.45); } html.vc #sheet::before { background: #3A3D42; }
html.vc .field, html.vc .tile, html.vc .box { background: #25282C; } html.vc .opt, html.vc .chip { background: #222529; }
html.vc .opt .r { box-shadow: inset 0 0 0 1.5px #55585E; } html.vc .chip svg { color: #F5F5F7; }
html.vc .opt.on, html.vc .chip.on { background: #F5F5F7; color: #111114; } html.vc .opt.on svg, html.vc .chip.on svg { color: #111114; }
html.vc .opt.on .r { background: #111114; } html.vc .opt.on .r::after { border-color: #fff; }
html.vc .link { color: #F5F5F7; background: #25282C; }
html.vc .tile.add { box-shadow: inset 0 0 0 1.5px #3E4146; color: #A4A4AA; }
html.vc .sug { box-shadow: inset 0 0 0 1px #2E3135; } html.vc .sug svg { stroke: #F5F5F7; }
html.vc .box.cur { box-shadow: inset 0 0 0 2px #F5F5F7; } html.vc .caret { background: #F5F5F7; }
html.vc .pill { background: #F5F5F7; color: #111114; } html.vc .pill.off { background: #2A2D31; color: #8E8E94; }
html.vc .foot b, html.vc .help { color: #F5F5F7; } html.vc .hi { background: #F5F5F7; }
</style>'''
def R2(a, b):
    global s
    assert a in s, a[:80]; s = s.replace(a, b, 1)
R2('</head>', DARK + '\n</head>')
R2('<button data-v="b">B · Light top</button>', '<button data-v="b">B · Light top</button><button data-v="c">C · Dark mode</button>')
R2('<button data-v="b">B</button></div>', '<button data-v="b">B</button><button data-v="c">C</button></div>')
R2("let V = /[?&]v=b/.test(location.search) ? 'b' : 'a';", "let V = (location.search.match(/[?&]v=([abc])/) || [0, 'a'])[1];")
R2("document.documentElement.className = 'v' + v;", "const cl = document.documentElement.classList; cl.remove('va', 'vb', 'vc'); (v === 'c' ? ['va', 'vc'] : ['v' + v]).forEach(c => cl.add(c));")
R2("if (orb) orb.dark(v === 'a'); }", "if (orb) orb.dark(v !== 'b'); }")
R2("fx.globalCompositeOperation = V === 'a' ? 'lighter' : 'source-over';", "fx.globalCompositeOperation = V !== 'b' ? 'lighter' : 'source-over';")
(here / 'proto10.src.html').write_text(s)
print('dark ok')
