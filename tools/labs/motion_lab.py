"""Motion lab: the built home page, light by default, with four living backgrounds."""
import os, re, shutil, sys

REPO = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", ".."))
SRC = REPO  # built site = repo root
LED = REPO + "/src"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/motion-lab"

CSS = """
:root,:root[data-theme="light"]{--bg:#FFFFFF;--panel:#FFFFFF;--panel2:#F5F6F4;--rule:#E3E5E1;--text:#121815;--muted:#5C635E;
 --green:#1F6B4E;--green-ink:#1F6B4E;--brass:#9A7433;--ox:#A3372F;--guil:#1F6B4E;color-scheme:light}
body{background:#fff}
.bgcanvas{position:fixed;inset:0;width:100vw;height:100vh;z-index:-1;pointer-events:none}
body[data-bg=aurora] .bgcanvas{filter:blur(40px) saturate(1.1);transform:scale(1.1)}
.top{background:rgba(255,255,255,.7)}
.panel,.factsheet,.exhibit,.flow{background:rgba(255,255,255,.78)!important;backdrop-filter:blur(10px)}
/* reveal */
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
.index li.rv:nth-child(2){transition-delay:.06s}.index li.rv:nth-child(3){transition-delay:.12s}.index li.rv:nth-child(4){transition-delay:.18s}
.index li.rv:nth-child(5){transition-delay:.24s}.index li.rv:nth-child(6){transition-delay:.3s}
/* chart bars grow */
.chart rect.bar{transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(0);transition:transform .9s cubic-bezier(.2,.8,.2,1)}
.in .chart rect.bar,.chart.in rect.bar{transform:none}
""" + "".join(f".in .chart rect.bar:nth-of-type({i}){{transition-delay:{i*0.03:.2f}s}}" for i in range(1, 25)) + """
/* cursor spotlight */
.spot{position:relative;isolation:isolate}
.spot::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:0;transition:opacity .3s;
 background:radial-gradient(260px circle at var(--mx,50%) var(--my,50%),rgba(31,107,78,.10),transparent 60%)}
.spot:hover::after{opacity:1}
/* ticker */
.ticker{overflow:hidden;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);background:rgba(255,255,255,.6);backdrop-filter:blur(6px);margin:0 0 6px}
.ticker .tt{display:flex;gap:46px;width:max-content;padding:11px 0;animation:tick 48s linear infinite;font:500 13px "IBM Plex Mono",monospace;color:var(--muted)}
.ticker b{color:var(--text);font-weight:500}.ticker i{font-style:normal;color:var(--green)}.ticker em{font-style:normal;color:var(--ox)}
.ticker:hover .tt{animation-play-state:paused}
@keyframes tick{to{transform:translateX(-50%)}}
.livecount{font:500 12.5px "IBM Plex Mono",monospace;color:var(--muted)}
.livecount b{color:var(--brass);font-weight:500}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none}.chart rect.bar{transform:none}.ticker .tt{animation:none}}
"""

TICKER_ITEMS = [
    ("KMCH", "reverse DCF", "<i>~18%</i> growth priced in"),
    ("GOLDEN THREAD", "median of 828 runs", "<i>22.9%</i> vs 15.8% Nifty 500"),
    ("GOLDEN THREAD", "p10 run", "<em>13.2%</em> below Nifty, kept on record"),
    ("7 AM DESK", "filings this week", "<i>4,869</i> read · 5 material"),
    ("7 AM DESK", "blind test", "<i>94/94</i> event types"),
    ("7 AM DESK", "number extraction", "<em>85.9%</em> vs 95% target"),
    ("INDIAN IT", "WACC range", "<i>12.1–14.3%</i>"),
    ("F1", "poles that became wins", "<i>42.5%</i>"),
    ("KMCH", "model", "<i>1,293</i> formulas · 0 errors"),
]

LOOKS = {
    "paths": ("Price paths", "A Monte Carlo fan of simulated price paths keeps drawing itself across the page, and bends away from your cursor. Green paths, a few brass and oxblood ones."),
    "stream": ("Filing stream", "Thousands of dots, one per filing, flow across and funnel to the right, the way the 7 AM Desk reads the market. A few glow brass: the material ones. A live counter runs in the hero."),
    "guilloche": ("Living guilloche", "The security-print rosette from a share certificate, slowly breathing and turning. Moving your mouse shifts its pattern."),
    "aurora": ("Moving aurora", "Soft green, brass and rose light drifting behind the page, with a glow that follows your cursor."),
}

if os.path.exists(OUT):
    shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)
shutil.copy(os.path.join(LED, "motion.js"), os.path.join(OUT, "assets", "motion.js"))
home = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
home = home.replace('data-theme="dark"', 'data-theme="light"')
home = home.replace('var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t', 'void 0')
tick = "".join(f"<span><b>{a}</b> · {b} · {c}</span>" for a, b, c in TICKER_ITEMS)
ticker = f'<div class="ticker" aria-label="Key figures"><div class="tt">{tick}{tick}</div></div>'
cards = []
for key, (name, blurb) in LOOKS.items():
    page = home.replace('<link rel="stylesheet" href="./assets/style.css">',
                        f'<link rel="stylesheet" href="./assets/style.css">\n<style>{CSS}</style>')
    page = page.replace("<body>", f'<body data-bg="{key}">', 1)
    page = page.replace('<div class="proof">', ticker + '<div class="proof">', 1)
    if key == "stream":
        page = page.replace('<p class="cred">', '<p class="livecount">Filings read this week: <b id="streamcount">4,869</b> and counting · each dot is one filing</p>\n<p class="cred">', 1)
    banner = (f'<div style="position:fixed;left:16px;bottom:16px;z-index:50;background:#121815;color:#fff;font:500 12.5px IBM Plex Mono,monospace;'
              f'padding:8px 12px;border-radius:8px;box-shadow:0 6px 20px rgba(0,0,0,.2)">Motion sample · {name} · <a href="lab.html" style="color:#E7C98F">all samples</a></div>')
    page = page.replace("</body>", banner + '<script src="./assets/motion.js"></script></body>')
    page = re.sub(r"<title>.*?</title>", f"<title>Motion sample: {name}</title>", page)
    open(os.path.join(OUT, f"motion-{key}.html"), "w", encoding="utf-8").write(page)
    cards.append((key, name, blurb))

lab = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Portfolio motion lab</title>
<meta name="claude:search" content="A chooser for four living, animated backgrounds for a finance portfolio website: simulated price paths, a stream of filings, a breathing guilloche rosette and a moving aurora. Each opens a full home page sample with scroll and cursor motion.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500&family=IBM+Plex+Sans:wght@400;500&display=swap">
<style>*{box-sizing:border-box}body{margin:0;font:16px/1.6 "IBM Plex Sans",sans-serif;color:#121815;background:#fff}
main{max-width:1100px;margin:0 auto;padding:48px 24px}h1{font:500 44px/1.1 Newsreader,serif;margin:0 0 10px}p.l{color:#5C635E;max-width:680px;margin:0 0 28px}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:22px}
a.c{display:block;border:1px solid #E3E5E1;border-radius:14px;padding:22px;color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}
a.c:hover{transform:translateY(-3px);box-shadow:0 14px 40px rgba(0,0,0,.08)}
.c b{font:500 26px Newsreader,serif;display:block;margin-bottom:6px}.c span{color:#5C635E;font-size:15px}.c em{display:block;margin-top:12px;color:#1F6B4E;font-style:normal;font-weight:500}
ul{color:#5C635E;padding-left:20px;margin:28px 0 0}li{margin:4px 0}
</style></head><body><main><h1>Pick the motion</h1>
<p class="l">Four living backgrounds, each on your real home page with a white base. On every one, the page also moves: sections rise in as you scroll, numbers count up, chart bars grow, cards light up under the cursor and a ticker of your results runs under the hero. Move your mouse around: the backgrounds react.</p>
<div class="g">""" + "".join(f'<a class="c" href="motion-{k}.html"><b>{n}</b><span>{b}</span><em>Open sample →</em></a>' for k, n, b in cards) + """</div>
<ul><li>All motion switches off for visitors who turn on reduced motion in their system settings, and pauses when the tab is in the background.</li>
<li>Backgrounds are drawn live in the browser, so there are no video files and the site stays fast.</li></ul></main></body></html>"""
open(os.path.join(OUT, "lab.html"), "w", encoding="utf-8").write(lab)
print("motion lab", OUT)
