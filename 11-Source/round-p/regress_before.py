# Round M P1 check: the page with the switch on Before must be round L exactly. Runs tools/regress.py's own compare,
# unchanged, with two differences: the page opens on Before (?poster&compare=before, the switch's own URL option), and
# the switch itself (preview chrome, not page content) is set invisible before each capture, so only the page is compared.
# usage: python3 regress_before.py <baseline-round> <index.html>       (writes tools/compare/<round>-vs-m-before/)
import sys, importlib.util
spec = importlib.util.spec_from_file_location('regress', '/home/claude/north-star/tools/regress.py')
regress = importlib.util.module_from_spec(spec); spec.loader.exec_module(regress)
_url = regress.page_url
regress.page_url = lambda p: _url(p) + '&compare=before'
regress.SETTLE_JS = ('async () => { document.querySelectorAll("[data-cmp]").forEach(e => e.style.visibility = "hidden"); '
                     'if (document.documentElement.classList.contains("round-m")) throw new Error("not on Before"); '
                     'return (' + regress.SETTLE_JS + ')(); }')
sys.argv = ['regress.py', 'compare', sys.argv[1], sys.argv[2], '--label', 'm-before'] + sys.argv[3:]
regress.main()
