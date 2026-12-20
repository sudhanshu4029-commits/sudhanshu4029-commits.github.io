"""Style lab: four light-first looks applied to the built Ledger home page.
Writes lab-*.html next to index.html in a copy of the site, plus lab.html (the chooser)."""
import os, re, shutil, sys

REPO = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", ".."))
SRC = REPO  # built site = repo root
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/style-lab"

BASE_LIGHT = """
:root,:root[data-theme="light"]{--bg:#FFFFFF;--panel:#FFFFFF;--panel2:#F5F6F4;--rule:#E3E5E1;--text:#121815;--muted:#5C635E;
 --green:#1F6B4E;--green-ink:#1F6B4E;--brass:#9A7433;--ox:#A3372F;--guil:#1F6B4E;color-scheme:light}
"""

STYLES = {
"aurora": ("Aurora", "White page with a soft mesh of green, brass and rose light that stays put while the content scrolls over it. Panels are frosted glass.", BASE_LIGHT + """
body{background:#fbfbf9}
body::before{content:"";position:fixed;inset:-10vmax;z-index:-1;pointer-events:none;
 background:
  radial-gradient(38vmax 30vmax at 12% 18%,rgba(62,156,116,.42),transparent 70%),
  radial-gradient(34vmax 28vmax at 88% 12%,rgba(194,160,106,.42),transparent 70%),
  radial-gradient(40vmax 34vmax at 78% 88%,rgba(217,112,95,.28),transparent 70%),
  radial-gradient(30vmax 26vmax at 20% 92%,rgba(90,140,200,.16),transparent 70%);
 filter:blur(10px);animation:drift 28s ease-in-out infinite alternate}
@keyframes drift{to{transform:translate3d(2vmax,-2vmax,0) scale(1.06)}}
.top{background:rgba(255,255,255,.55)}
.panel,.factsheet,.exhibit,.flow{background:rgba(255,255,255,.62)!important;backdrop-filter:blur(14px) saturate(1.2);border-color:rgba(255,255,255,.8)!important;box-shadow:0 10px 40px rgba(20,40,30,.08)}
.proof{border-color:rgba(18,24,21,.12)}
.index a:hover{background:rgba(255,255,255,.55)}
.hero h1 em{background:linear-gradient(90deg,#1F6B4E,#9A7433);-webkit-background-clip:text;background-clip:text;color:transparent}
.guil{opacity:.35}
@media (prefers-reduced-motion:reduce){body::before{animation:none}}
"""),

"blueprint": ("Model sheet", "Pure white with a fixed fine grid, like a modelling pad. Section rules, cell-style numbers and a green ink that reads like a printed model.", BASE_LIGHT + """
body{background-color:#fff;background-image:
 linear-gradient(rgba(31,107,78,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(31,107,78,.07) 1px,transparent 1px),
 linear-gradient(rgba(31,107,78,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(31,107,78,.035) 1px,transparent 1px);
 background-size:120px 120px,120px 120px,24px 24px,24px 24px;background-attachment:fixed}
.top{background:rgba(255,255,255,.9)}
.panel,.factsheet,.exhibit,.flow{border-radius:2px!important;border:1px solid #121815!important;box-shadow:6px 6px 0 rgba(31,107,78,.18)}
.btn{border-radius:2px;background:#121815;border-color:#121815}.btn.ghost{background:#fff;color:#121815;border-color:#121815}
.proof{border-top:2px solid #121815;border-bottom:2px solid #121815}
.proof div{border-left:1px dashed #121815}
.proof b{color:#1F6B4E}
.hero h1{font-family:"IBM Plex Sans",sans-serif;font-weight:600;letter-spacing:-.035em}
.hero h1 em{font-family:Newsreader,serif;font-weight:500;color:#1F6B4E}
.index a{grid-template-columns:110px 1fr 220px 24px}
.index li{border-bottom:1px dashed #121815}
.index .k b{background:#E8F1EC;padding:2px 8px;display:inline-block}
.sechead{border-bottom:2px solid #121815}
.guil{opacity:.25}
"""),

"banknote": ("Banknote", "White security paper with a large guilloche rosette fixed in the background, as on a share certificate or a rupee note. Fine-line borders and a deep green and oxblood print.", BASE_LIGHT + """
body{background:#fff}
body::before{content:"";position:fixed;right:-26vmax;top:50%;width:70vmax;height:70vmax;transform:translateY(-50%);z-index:-1;pointer-events:none;
 background:url("data:image/svg+xml,ROSETTE") center/contain no-repeat;opacity:.38}
body::after{content:"";position:fixed;inset:0;z-index:-2;pointer-events:none;
 background:repeating-linear-gradient(135deg,rgba(31,107,78,.035) 0 1px,transparent 1px 7px)}
.top{background:rgba(255,255,255,.92)}
.panel,.factsheet,.exhibit,.flow{background:rgba(255,255,255,.9)!important;border:1px solid #1F6B4E!important;outline:1px solid rgba(31,107,78,.35);outline-offset:3px;border-radius:4px!important}
.hero h1{font-weight:400}
.hero h1 em{color:#A3372F}
.eyebrow,.kicker{color:#A3372F}
.proof{border-top:3px double #1F6B4E;border-bottom:3px double #1F6B4E}
.proof b{font-family:Newsreader,serif;font-size:38px}
.btn{background:#1F6B4E;border-color:#1F6B4E;border-radius:3px}
.guil{opacity:.6;height:70px}
"""),

"signal": ("Signal", "Stark white editorial page with one bold green field behind the hero that stays fixed, so the work slides up over it like a report cover. Big numbers, no ornament.", BASE_LIGHT + """
body{background:#fff}
body::before{content:"";position:fixed;left:0;right:0;top:0;height:92vh;z-index:-1;pointer-events:none;
 background:linear-gradient(160deg,#0F3D2E 0%,#1F6B4E 55%,#2E8B66 100%)}
.top{background:transparent;border-bottom-color:rgba(255,255,255,.18)}
.top .brand b,.top nav a{color:#F3F1EA}.top .brand span{color:rgba(243,241,234,.7)}
.top .iconbtn{color:#F3F1EA;border-color:rgba(255,255,255,.3)}
.hero{color:#F3F1EA;padding-bottom:70px}
.hero h1,.hero .lede,.cred{color:#F3F1EA}.hero .lede{opacity:.85}
.hero h1 em{color:#E7C98F}
.eyebrow{color:#E7C98F}
.btn{background:#F3F1EA;color:#0F3D2E;border-color:#F3F1EA}.btn.ghost{background:transparent;color:#F3F1EA;border-color:rgba(255,255,255,.45)}
.hero .panel{background:#fff}
.proof,.sec{background:#fff;position:relative}
.proof{margin:0 -28px;padding:0 28px;border:0;box-shadow:0 -30px 60px rgba(0,0,0,.12)}
.proof b{font-size:40px;color:#1F6B4E}
.wrap>.sec{margin:0 -28px;padding-left:28px;padding-right:28px}
.index .t b{font-size:28px}
.guil{opacity:.3}
"""),
}

def rosette():
    import math
    paths = []
    for ring in range(6):
        R = 46 - ring * 6
        pts = []
        for i in range(0, 721):
            t = i / 720 * 2 * math.pi
            r = R + 1.1 * math.sin(t * (24 + ring * 8)) + 0.5 * math.cos(t * 9)
            pts.append(f"{50 + r * math.cos(t):.2f},{50 + r * math.sin(t):.2f}")
        col = "%231F6B4E" if ring % 2 == 0 else "%239A7433"
        paths.append(f"<path d='M{' L'.join(pts)}Z' fill='none' stroke='{col}' stroke-width='.12'/>")
    return "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>" + "".join(paths) + "</svg>"

if os.path.exists(OUT):
    shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)
home = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
home = home.replace('data-theme="dark"', 'data-theme="light"')
# preview pages ignore a stored theme so each sample shows its light look
home = home.replace('var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t', 'void 0')
cards = []
for key, (name, blurb, css) in STYLES.items():
    css = css.replace("ROSETTE", rosette().replace('"', "'").replace("<", "%3C").replace(">", "%3E").replace("#", "%23"))
    banner = (f'<div style="position:fixed;left:16px;bottom:16px;z-index:50;background:#121815;color:#fff;font:500 12.5px IBM Plex Mono,monospace;'
              f'padding:8px 12px;border-radius:8px;box-shadow:0 6px 20px rgba(0,0,0,.2)">Style sample · {name} · <a href="lab.html" style="color:#E7C98F">all styles</a></div>')
    page = home.replace('<link rel="stylesheet" href="./assets/style.css">',
                        f'<link rel="stylesheet" href="./assets/style.css">\n<style>{css}</style>')
    page = page.replace("</body>", banner + "</body>")
    page = re.sub(r"<title>.*?</title>", f"<title>Style sample: {name}</title>", page)
    open(os.path.join(OUT, f"lab-{key}.html"), "w", encoding="utf-8").write(page)
    cards.append((key, name, blurb))

lab = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Portfolio style lab</title>
<meta name="claude:search" content="A chooser page for four light-first visual styles of a finance portfolio website: Aurora mesh gradient, Model sheet grid paper, Banknote guilloche security print, and Signal bold green cover. Each opens a full home page sample.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500&family=IBM+Plex+Sans:wght@400;500&display=swap">
<style>*{box-sizing:border-box}body{margin:0;font:16px/1.6 "IBM Plex Sans",sans-serif;color:#121815;background:#fff}
main{max-width:1100px;margin:0 auto;padding:48px 24px}h1{font:500 44px/1.1 Newsreader,serif;margin:0 0 10px}p.l{color:#5C635E;max-width:640px;margin:0 0 32px}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:22px}
a.c{display:block;border:1px solid #E3E5E1;border-radius:14px;overflow:hidden;color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}
a.c:hover{transform:translateY(-3px);box-shadow:0 14px 40px rgba(0,0,0,.08)}
.sw{height:150px}.c div.t{padding:16px 18px}.c b{font:500 24px Newsreader,serif;display:block}.c span{color:#5C635E;font-size:14.5px}
.sw.aurora{background:radial-gradient(60% 80% at 15% 20%,rgba(62,156,116,.45),transparent),radial-gradient(50% 70% at 85% 15%,rgba(194,160,106,.5),transparent),radial-gradient(60% 80% at 75% 95%,rgba(217,112,95,.3),transparent),#fbfbf9}
.sw.blueprint{background-color:#fff;background-image:linear-gradient(rgba(31,107,78,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(31,107,78,.12) 1px,transparent 1px);background-size:20px 20px;border-bottom:2px solid #121815}
.sw.banknote{background:repeating-radial-gradient(circle at 75% 50%,rgba(31,107,78,.22) 0 1px,transparent 1px 6px),#fff}
.sw.signal{background:linear-gradient(160deg,#0F3D2E,#1F6B4E 55%,#2E8B66)}
</style></head><body><main><h1>Pick a look</h1>
<p class="l">Four light-first directions for the home page, each a full working sample with your real content. Scroll each one: the backgrounds stay fixed while the page moves.</p>
<div class="g">""" + "".join(f'<a class="c" href="lab-{k}.html"><div class="sw {k}"></div><div class="t"><b>{n}</b><span>{b}</span></div></a>' for k, n, b in cards) + "</div></main></body></html>"
open(os.path.join(OUT, "lab.html"), "w", encoding="utf-8").write(lab)
print("lab written", OUT, [c[0] for c in cards])
