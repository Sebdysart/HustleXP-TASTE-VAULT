import pathlib
here = pathlib.Path(__file__).parent
s = (here / 'proto8.src.html').read_text()
def R(a, b, n=1):
    global s
    assert a in s, a[:80]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
R('Onb-8', 'Onb-9', 0)
R('html.compact .wsub { display: none; }', 'html.compact .wsub { display: none; } .chips.hide { display: none; } #seeEx { margin-top: 6px; }')
R("<div class=\"sub wsub\" data-in>Describe what needs doing. Review a local business's quote before choosing and paying.</div>", '<div class="sub wsub" data-in>Get quotes from local businesses.</div>')
R('<div class="ctl" data-in><div class="field task" id="taskTap"><span id="taskShow"></span></div></div>', '<div class="ctl" data-in><div class="field task" id="taskTap"><span id="taskShow"></span></div><div class="help">Type what you need, or tap an example.</div></div>')
R('<div data-in><div class="exl" id="exl">Or tap an example</div><div class="chips" id="chips"></div></div>', '<div data-in><div class="link" id="seeEx">See examples</div><div class="chips hide" id="chips"></div></div>')
R('<div class="foot">Already have an account? <b id="signIn">Sign in</b>', '<div class="foot">Have an account? <b id="signIn">Sign in</b>')
R("const WT = () => Math.min(180, Hd * 0.21);", "const WT = () => Hd < 760 ? Hd * 0.22 : Math.min(260, Hd * 0.3);")
R("if (screen === 'welcome') return { y: topY() + WT() / 2 + 2, d: Math.min(130, WT() - 40) };", "if (screen === 'welcome') return { y: topY() + WT() / 2 + 4, d: Math.min(176, WT() - 44) };")
R(" $('exl').textContent = 'Or tap an example'; $('exl').classList.remove('hot');", "")
R("if (screen === 'welcome') { $('exl').textContent = 'Type what you need, or tap an example.'; $('exl').classList.add('hot'); }", "if (screen === 'welcome') showEx();")
R("For example, deep clean my apartment this weekend", "For example, clean my apartment")
R("$('chips').addEventListener('click',", "function showEx() { $('chips').classList.remove('hide'); $('seeEx').style.display = 'none'; }\n$('seeEx').addEventListener('click', showEx);\n$('chips').addEventListener('click',")
R("[...$('chips').children].forEach(c => c.classList.remove('on'));\")", "[...$('chips').children].forEach(c => c.classList.remove('on')); $('chips').classList.add('hide'); $('seeEx').style.display = '';\")") if "[...$('chips').children].forEach(c => c.classList.remove('on'));\")" in s else None
(here / 'proto9.src.html').write_text(s)
print('ok')
