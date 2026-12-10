import pathlib
here = pathlib.Path(__file__).parent
s = (here / 'proto11.src.html').read_text()
def R(a, b, n=1):
    global s
    assert a in s, a[:90]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
R('Onb-11', 'Onb-12', 0)
R("A clickable phone prototype of an easy, large-type customer onboarding built for any age", "A clickable phone prototype of a calm, dark, large-type customer onboarding where a short chat takes the request; built for any age")
# ---- no hero: the flow's directives carry the screen (Martin, Dec 9) ----
R("import { createOrb } from './orb.js';\n", "")
R("let orb = null; try { orb = createOrb($('orb'), { reduced }); } catch (e) { orb = null; }", "let orb = null;")
R("""let HERO = (location.search.match(/[?&]hero=(orb|faceless|mark)/) || [0, ''])[1], INTAKE = (location.search.match(/[?&]intake=(steps|chat)/) || [0, ''])[1];
try { HERO = HERO || localStorage.getItem('onb11h') || 'orb'; INTAKE = INTAKE || localStorage.getItem('onb11i') || 'steps'; } catch (e) { HERO = HERO || 'orb'; INTAKE = INTAKE || 'steps'; }""",
  "let HERO = 'none', INTAKE = 'chat';")
R("try { localStorage.setItem('onb11h', h); } catch (e) { /* no storage */ } ", "")
R("try { localStorage.setItem('onb11i', i); } catch (e) { /* no storage */ } ", "")
R('<div class="segl">Intake</div><div class="seg" id="seg"><button data-i="steps">Steps</button><button data-i="chat">Chat</button></div><div class="segl">Hero</div><div class="seg"><button data-h="orb">Orb</button><button data-h="faceless">Faceless</button><button data-h="mark">Bolt mark</button></div></div>', '</div>')
R('<div class="seg" id="segp"><button data-i="steps">Steps</button><button data-i="chat">Chat</button><button data-h="orb">Orb</button><button data-h="faceless">Plain</button><button data-h="mark">Bolt</button></div>', '<div class="seg" id="segp" style="display:none !important"></div>')
# ---- layout: content from the top, left-aligned ----
R("p.style.top = (p.id === 'p-welcome' ? topY() + WT() : p.id === 'p-chat' ? topY() + CH : paneTop())", "p.style.top = (p.id === 'p-welcome' ? topY() + Math.min(110, Hd * 0.1) : p.id === 'p-chat' ? topY() + 4 : topY() + 14)")
R('<div id="status">Checking your code…</div>', '<div id="spin" aria-hidden="true"></div><div id="status" role="status">Checking your code…</div>')
R("</head>", """<style id="r12">
#sheet { display: none; } #orbWrap { display: none !important; }
html.va #bg { background: radial-gradient(120% 50% at 20% 0%, #1D2024 0%, #121416 58%, #0D0E10 100%); }
.pane { padding-top: 0; }
.h1 { font-size: 38px; line-height: 43px; letter-spacing: -0.04em; text-align: left; } .h2 { font-size: 30px; line-height: 35px; text-align: left; }
.sub, .help, .excap, .exl { text-align: left; } .sub { margin-top: 10px; }
.link { margin-left: 0 !important; margin-right: 0 !important; align-self: flex-start; } .ctl { display: flex; flex-direction: column; } .ctl > .field, .ctl > .boxes, .ctl > .tiles, .ctl > .sug { align-self: stretch; }
.tlinks { justify-content: flex-start; gap: 24px; } .tiles { justify-content: flex-start; } .field.big { justify-content: flex-start; padding-left: 18px; }
.chips { width: 100%; } .opts { width: 100%; }
#spin { position: absolute; left: 50%; width: 44px; height: 44px; margin-left: -22px; border-radius: 50%; box-shadow: inset 0 0 0 3px #2A2D31; opacity: 0; transition: opacity 300ms; z-index: 6; }
#spin::before { content: ''; position: absolute; inset: 0; border-radius: 50%; border: 3px solid transparent; border-top-color: #F5F5F7; animation: spin .9s linear infinite; }
#spin.ok { background: #F5F5F7; box-shadow: none; } #spin.ok::before { animation: none; border: solid #111114; border-width: 0 3px 3px 0; inset: auto; left: 16px; top: 9px; width: 9px; height: 18px; border-radius: 0; transform: rotate(45deg); }
@keyframes spin { to { transform: rotate(360deg); } }
#status { font-size: 18px; color: #F5F5F7; font-weight: 600; }
</style>
</head>""")
# verify and send: a quiet spinner and words instead of the character
R("orb.set('verify'); $('status').style.top = Hd * 0.42 + 100 + 'px'; $('status').style.opacity = 1; }, 500);",
  "$('spin').classList.remove('ok'); $('spin').style.top = Hd * 0.42 + 'px'; $('spin').style.opacity = 1; $('status').style.top = Hd * 0.42 + 62 + 'px'; $('status').style.opacity = 1; }, 500);")
R("$('status').textContent = 'Code accepted'; orb.set('done');", "$('status').textContent = 'Code accepted'; $('spin').classList.add('ok'); if (!reduced) $('spin').animate([{ transform: 'scale(0.6)' }, { transform: 'scale(1.12)', offset: 0.6 }, { transform: 'none' }], { duration: 420, easing: CB });")
R("setTimeout(() => { $('status').style.opacity = 0; setTimeout(() => { $('status').textContent = 'Checking your code…'; }, 400); state.verified",
  "setTimeout(() => { $('status').style.opacity = 0; $('spin').style.opacity = 0; setTimeout(() => { $('status').textContent = 'Checking your code…'; }, 400); state.verified")
R("$('status').textContent = 'Sending your request…'; $('status').style.top = orbTarget().y + 78 + 'px'; $('status').style.opacity = 1;",
  "$('status').textContent = 'Sending your request…'; $('spin').classList.remove('ok'); $('spin').style.top = Hd * 0.42 + 'px'; $('spin').style.opacity = 1; $('status').style.top = Hd * 0.42 + 62 + 'px'; $('status').style.opacity = 1;")
R("setTimeout(() => { $('status').style.opacity = 0; setTimeout(() => { $('status').textContent = 'Checking your code…'; }, 400); }, 1100);",
  "setTimeout(() => { $('status').style.opacity = 0; $('spin').style.opacity = 0; setTimeout(() => { $('status').textContent = 'Checking your code…'; }, 400); }, 1100);")
R("setTimeout(() => { O.fly = performance.now(); }, 380); setTimeout(review, 760);", "setTimeout(review, 900);")
# welcome: chat only now, so the first step says so
R('<div class="pill off" id="taskGo">Continue</div>', '<div class="pill off" id="taskGo">Continue</div>')
(here / 'proto12.src.html').write_text(s)
print('ok')
