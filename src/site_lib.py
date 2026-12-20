"""Site library: page shell, building blocks, charts and the KMCH explorer.
src/build.py execs this file first, so everything here is available to it.
See docs/ for how the site is put together."""
import html, math, os, shutil, json

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repository root = site root
SITE = REPO                                     # GitHub Pages serves the repo root of main
SRC = os.path.join(REPO, "src")
ROBUSTNESS = os.path.join(REPO, "data", "gt_robustness.json")
NAME = "Sudhanshu Singh"
EMAIL = "sudhanshu4029@gmail.com"
PHONE = "+91 82379 36439"
LINKEDIN = "https://www.linkedin.com/in/singh-sudhanshu"
DISCLAIMER = ("Educational project and personal study. This is not investment advice, not a research report, "
              "and not a recommendation to buy, sell or hold any security. I am not registered with SEBI as a "
              "research analyst or investment adviser. Backtested and historical results are research findings "
              "and do not indicate future returns.")

def esc(s):
    return html.escape(s, quote=True)

# ---------------------------------------------------------------- guilloche + seal
def guilloche(w=1200, h=46, waves=7):
    paths = []
    for k in range(waves):
        ph = k * math.pi / waves
        pts = []
        for i in range(0, w + 1, 6):
            t = i / w * 2 * math.pi * 9
            y = h / 2 + (h / 2 - 3) * math.sin(t + ph) * math.cos(t / 3.0 + ph / 2)
            pts.append(f"{i},{y:.1f}")
        paths.append('<path d="M' + " L".join(pts) + '"/>')
    return (f'<svg class="guil" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
            + "".join(paths) + "</svg>")

def seal():
    rings = []
    for k in range(18):
        a = k * math.pi / 9
        rings.append(f'<ellipse cx="17" cy="17" rx="14" ry="6.2" transform="rotate({math.degrees(a):.0f} 17 17)"/>')
    return ('<svg class="seal" viewBox="0 0 34 34" aria-hidden="true"><g fill="none" stroke="var(--green)" stroke-width=".45" opacity=".9">'
            + "".join(rings) + '</g><circle cx="17" cy="17" r="8.2" fill="var(--bg)" stroke="var(--brass)" stroke-width=".8"/>'
            '<text x="17" y="20.3" text-anchor="middle" font-family="Newsreader,Georgia,serif" font-size="9" fill="var(--text)">SS</text></svg>')

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#0F1210"/>'
           '<circle cx="16" cy="16" r="11.5" fill="none" stroke="#3E9C74" stroke-width="1.2"/>'
           '<text x="16" y="21" font-family="Georgia,serif" font-size="13" fill="#ECE8DF" text-anchor="middle">SS</text></svg>')

# ---------------------------------------------------------------- page shell
JUMP = []  # filled with (title, kicker, href-from-root)

def page(title, desc, body, path, depth, scripts="", bg="guilloche"):
    up = ("../" * depth) or "./"
    jump_items = "".join(f'<li><a href="{up}{h}">{esc(t)}<span>{esc(k)}</span></a></li>' for t, k, h in JUMP)
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#FFFFFF">
<link rel="canonical" href="https://sudhanshu4029-commits.github.io/{path}">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400;1,6..72,500&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body data-bg="{bg}">
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{up}">{seal()}<span><b>{NAME}</b><span>FINANCE · VALUATION · RESEARCH</span></span></a>
<nav aria-label="Main">
<a href="{up}#work" class="hide-s">Work</a><a href="{up}#about" class="hide-s">About</a><a href="{up}#contact" class="hide-s">Contact</a>
<button class="iconbtn" id="jumpbtn" type="button" aria-label="Jump to a project">Jump <kbd>Ctrl K</kbd></button>
<button class="iconbtn" id="themebtn" type="button" aria-label="Switch light or dark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg></button>
</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot">{guilloche()}<div class="wrap cols">
<div><p><b style="color:var(--text);font-weight:500">{NAME}</b> · PGDM (Finance), FORE School of Management</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}">LinkedIn</a></p></div>
<div><p class="small" style="max-width:460px">All projects are educational and personal study. Nothing on this site is investment advice or a recommendation. <a href="{up}disclaimer/">Disclosure</a>.</p></div>
</div></footer>
<dialog class="jump" id="jump" aria-label="Jump to a project"><input id="jq" type="text" placeholder="Jump to a project…" autocomplete="off"><ul id="jl">{jump_items}</ul></dialog>
<script>
(function(){{
var r=document.documentElement,tb=document.getElementById("themebtn");
tb.addEventListener("click",function(){{var n=r.dataset.theme==="light"?"dark":"light";r.dataset.theme=n;try{{localStorage.setItem("theme",n)}}catch(e){{}}}});
var d=document.getElementById("jump"),q=document.getElementById("jq"),l=document.getElementById("jl");
function items(){{return Array.prototype.filter.call(l.querySelectorAll("a"),function(a){{return a.parentNode.style.display!=="none"}})}}
function open(){{if(!d.open){{d.showModal();q.value="";filt();q.focus()}}}}
function filt(){{var v=q.value.toLowerCase();l.querySelectorAll("li").forEach(function(li){{li.style.display=li.textContent.toLowerCase().indexOf(v)>-1?"":"none"}});sel(0)}}
var si=0;function sel(i){{var a=items();a.forEach(function(x){{x.classList.remove("sel")}});if(a.length){{si=(i+a.length)%a.length;a[si].classList.add("sel")}}}}
document.getElementById("jumpbtn").addEventListener("click",open);
document.addEventListener("keydown",function(e){{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k"){{e.preventDefault();open()}}}});
q.addEventListener("input",filt);
q.addEventListener("keydown",function(e){{if(e.key==="ArrowDown"){{e.preventDefault();sel(si+1)}}else if(e.key==="ArrowUp"){{e.preventDefault();sel(si-1)}}else if(e.key==="Enter"){{var a=items()[si];if(a)location.href=a.href}}}});
d.addEventListener("click",function(e){{if(e.target===d)d.close()}});
}})();
</script>
{scripts}
<script src="{up}assets/motion.js"></script>
</body>
</html>
"""

# ---------------------------------------------------------------- building blocks
def stats(items):
    return '<dl class="figs">' + "".join(
        f'<div><dt>{esc(n)}</dt><dd>{esc(l)}</dd></div>' for n, l in items) + "</dl>"

def flow(steps, label):
    lis = "".join(f'<li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a, b in steps)
    return f'<figure class="flowfig"><ol class="flow" style="--n:{len(steps)}" aria-label="{esc(label)}">{lis}</ol></figure>'

def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

EXN = [0]
def exno():
    return "@N@"  # numbered in display order by project()

def shots(items, depth):
    up = "../" * depth
    out = []
    for i, (f, cap) in enumerate(items):
        n = exno()
        wide = " wide" if (len(items) % 2 == 1 and i == 0) else ""
        out.append(f'<figure class="exhibit{wide}"><figcaption><b>Exhibit {n}</b>{esc(cap)}</figcaption>'
                   f'<a href="{up}img/{f}"><img src="{up}img/{f}" alt="{esc(cap)}" loading="lazy"></a></figure>')
    return '<div class="shots">' + "".join(out) + "</div>"

def chartfig(svg, cap, legend=""):
    n = exno()
    return (f'<figure class="exhibit chartfig"><figcaption><b>Exhibit {n}</b>{cap}</figcaption>'
            f'<div class="chartwrap">{svg}</div>{legend}</figure>')

def chips(items):
    return '<p class="tags">' + "".join(f"<span>{esc(x)}</span>" for x in items) + "</p>"

# ---------------------------------------------------------------- charts
def robustness_svg(compact=False):
    """Histogram of the Golden Thread robustness runs, from data/gt_robustness.json."""
    d = json.load(open(ROBUSTNESS))
    n, med, p10, beat = d["runs"], d["median"], d["p10"], d["share_beating_nifty"]
    lo, hi, step, counts = d["bin_low"], d["bin_high"], d["bin_step"], d["counts"]
    W, H, L, R, T, B = (560, 300, 34, 10, 40, 40) if compact else (760, 320, 44, 16, 44, 46)
    pw, ph = W - L - R, H - T - B
    ytop = ((max(counts) // 20) + 1) * 20
    x = lambda v: L + (v - lo) / (hi - lo) * pw
    y = lambda c: T + ph - c / ytop * ph
    uid = "c" if compact else "f"
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="rb{uid}t rb{uid}d" class="chart">',
         f'<title id="rb{uid}t">{n} robustness runs: yearly return after tax</title>',
         f'<desc id="rb{uid}d">Histogram of the after-tax yearly return of {n} variations of the momentum strategy, Oct 2020 to Dec 2026. Median {med:.1f}%, 10th percentile {p10:.1f}%, Nifty 500 15.8%.</desc>']
    for c in range(0, ytop + 1, 20):
        p.append(f'<line x1="{L}" x2="{W-R}" y1="{y(c):.1f}" y2="{y(c):.1f}" class="grid"/>'
                 f'<text x="{L-6}" y="{y(c)+4:.1f}" class="tick" text-anchor="end">{c}</text>')
    for i, c in enumerate(counts):
        if not c:
            continue
        a, b = lo + i * step, lo + (i + 1) * step
        x0, x1 = x(a) + 1, x(b) - 1
        cls = "bar lo" if b <= 15.82 else "bar"
        p.append(f'<rect x="{x0:.1f}" y="{y(c):.1f}" width="{x1-x0:.1f}" height="{T+ph-y(c):.1f}" rx="1.5" class="{cls}">'
                 f'<title>{a:.1f}% to {b:.1f}% a year: {c} runs</title></rect>')
    for v in range(0, 51, 10):
        p.append(f'<text x="{x(v):.1f}" y="{T+ph+17}" class="tick" text-anchor="middle">{v}%</text>')
    p.append(f'<line x1="{L}" x2="{W-R}" y1="{T+ph}" y2="{T+ph}" class="axis"/>')
    p.append(f'<text x="{L+pw/2}" y="{H-6}" class="tick" text-anchor="middle">Yearly return after modelled costs and tax · Oct 2020 to Dec 2026</text>')
    p.append(f'<text x="{L-30}" y="{T-26}" class="tick">Runs</text>')
    for v, lab, cls, lcls, dy, anc, dx in [(p10, f"p10 {p10:.1f}%", "p10", "ox", -24, "end", -5),
                                          (15.82, "Nifty 500 15.8%", "ref", "mu", ph*0.22+14, "end", -5),
                                          (med, f"Median {med:.1f}%", "med", "br", -24, "start", 5)]:
        p.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{T-14}" y2="{T+ph}" class="{cls}"/>'
                 f'<text x="{x(v)+dx:.1f}" y="{T+dy+4}" class="lab {lcls}" text-anchor="{anc}">{lab}</text>')
    p.append("</svg>")
    return "".join(p), n, med, p10, beat

def bars_svg(groups, series, colors, title, ymax, fmt="{:.0%}", W=720, H=300):
    """Grouped bar chart. groups: [(label, sublabel, [v1,v2,v3])]."""
    L, R, T, B = 46, 12, 20, 56
    pw, ph = W - L - R, H - T - B
    y = lambda v: T + ph - v / ymax * ph
    ns = len(series)
    gw = pw / len(groups)
    bw = min(64, (gw - 60) / ns)
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" class="chart"><title>{esc(title)}</title>']
    step = ymax / 4
    for k in range(5):
        v = k * step
        p.append(f'<line x1="{L}" x2="{W-R}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="grid"/>'
                 f'<text x="{L-6}" y="{y(v)+4:.1f}" class="tick" text-anchor="end">{fmt.format(v)}</text>')
    for gi, (lab, sub, vals) in enumerate(groups):
        gx = L + gi * gw + (gw - ns * bw - (ns - 1) * 8) / 2
        for si, v in enumerate(vals):
            bx = gx + si * (bw + 8)
            hgt = max(T + ph - y(v), 0)
            p.append(f'<rect x="{bx:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{hgt:.1f}" rx="1.5" class="bar {colors[si]}">'
                     f'<title>{esc(series[si])}: {fmt.format(v)}</title></rect>'
                     f'<text x="{bx+bw/2:.1f}" y="{y(v)-6:.1f}" class="lab" text-anchor="middle">{fmt.format(v)}</text>')
        cx = L + gi * gw + gw / 2
        p.append(f'<text x="{cx:.1f}" y="{T+ph+20}" class="lab" text-anchor="middle">{esc(lab)}</text>'
                 f'<text x="{cx:.1f}" y="{T+ph+37}" class="tick" text-anchor="middle">{esc(sub)}</text>')
    p.append(f'<line x1="{L}" x2="{W-R}" y1="{T+ph}" y2="{T+ph}" class="axis"/></svg>')
    return "".join(p)

def legend(items):
    return '<div class="legend">' + "".join(f'<span><i style="background:{c}"></i>{esc(t)}</span>' for t, c in items) + "</div>"

def funnel_svg(steps, title, W=720):
    """Horizontal funnel: [(label, value)] with log-scaled widths."""
    rowh, L = 40, 210
    H = rowh * len(steps) + 10
    mx = math.log10(steps[0][1] + 1)
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" class="chart"><title>{esc(title)}</title>']
    for i, (lab, v) in enumerate(steps):
        wv = (W - L - 70) * max(math.log10(v + 1) / mx, 0.02)
        yy = 6 + i * rowh
        cls = "bar br" if i == len(steps) - 1 else "bar"
        p.append(f'<text x="{L-12}" y="{yy+20}" class="lab" text-anchor="end">{esc(lab)}</text>'
                 f'<rect x="{L}" y="{yy+4}" width="{wv:.1f}" height="{rowh-14}" rx="2" class="{cls}" style="opacity:{1-i*0.12:.2f}"/>'
                 f'<text x="{L+wv+8:.1f}" y="{yy+20}" class="lab" style="font-family:IBM Plex Mono,monospace">{v:,}</text>')
    p.append("</svg>")
    return "".join(p)

def dots_svg(rows, title, W=720):
    """Beta and WACC per company: two aligned dot rows. rows: [(name, beta, wacc)]."""
    L, R, T, rowh = 120, 24, 30, 38
    H = T + rowh * len(rows) + 30
    half = (W - L - R) / 2 - 20
    bx = lambda b: L + (b - 0.8) / (1.2 - 0.8) * half
    wx = lambda w: L + half + 40 + (w - 0.11) / (0.15 - 0.11) * half
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" class="chart"><title>{esc(title)}</title>',
         f'<text x="{L}" y="14" class="lab br">Beta vs Nifty 50 (5-year weekly)</text>',
         f'<text x="{L+half+40}" y="14" class="lab br">WACC</text>']
    for v in (0.8, 0.9, 1.0, 1.1, 1.2):
        p.append(f'<line x1="{bx(v):.1f}" x2="{bx(v):.1f}" y1="{T-4}" y2="{H-26}" class="grid"/>'
                 f'<text x="{bx(v):.1f}" y="{H-10}" class="tick" text-anchor="middle">{v:.1f}</text>')
    for v in (0.11, 0.12, 0.13, 0.14, 0.15):
        p.append(f'<line x1="{wx(v):.1f}" x2="{wx(v):.1f}" y1="{T-4}" y2="{H-26}" class="grid"/>'
                 f'<text x="{wx(v):.1f}" y="{H-10}" class="tick" text-anchor="middle">{v:.0%}</text>')
    p.append(f'<line x1="{bx(1.0):.1f}" x2="{bx(1.0):.1f}" y1="{T-4}" y2="{H-26}" class="ref"/>')
    for i, (nm, b, w) in enumerate(rows):
        yy = T + 10 + i * rowh
        p.append(f'<text x="{L-14}" y="{yy+4}" class="lab" text-anchor="end">{esc(nm)}</text>'
                 f'<line x1="{bx(0.8):.1f}" x2="{bx(b):.1f}" y1="{yy}" y2="{yy}" stroke="var(--rule)" stroke-width="2"/>'
                 f'<circle cx="{bx(b):.1f}" cy="{yy}" r="6" fill="var(--green)"><title>{esc(nm)} beta {b:.2f}</title></circle>'
                 f'<text x="{bx(b)+11:.1f}" y="{yy+4}" class="tick">{b:.2f}</text>'
                 f'<line x1="{wx(0.11):.1f}" x2="{wx(w):.1f}" y1="{yy}" y2="{yy}" stroke="var(--rule)" stroke-width="2"/>'
                 f'<circle cx="{wx(w):.1f}" cy="{yy}" r="6" fill="var(--brass)"><title>{esc(nm)} WACC {w:.1%}</title></circle>'
                 f'<text x="{wx(w)+11:.1f}" y="{yy+4}" class="tick">{w:.1%}</text>')
    p.append("</svg>")
    return "".join(p)

# ---------------------------------------------------------------- KMCH explorer (% vs base only)
KMCH_WACC = [11.18, 11.68, 12.18, 12.68, 13.18]
KMCH_EXIT = [12, 13, 14, 15, 16]
KMCH_GRID = [[-9.0, -2.7, 3.7, 10.0, 16.4],
             [-10.6, -4.4, 1.8, 8.0, 14.3],
             [-12.2, -6.1, 0.0, 6.1, 12.2],
             [-13.8, -7.8, -1.8, 4.2, 10.2],
             [-15.3, -9.4, -3.5, 2.4, 8.2]]

def kmch_explorer():
    def cell(v, i, j):
        cls = "pos" if v > 0.05 else ("neg" if v < -0.05 else "")
        base = " base" if (i, j) == (2, 2) else ""
        return f'<td class="{cls}{base}" data-i="{i}" data-j="{j}">{v:+.1f}%</td>'.replace("+0.0%", "±0.0%")
    head = "".join(f"<th scope=\"col\">{e}×</th>" for e in KMCH_EXIT)
    body = "".join(f'<tr><th scope="row">{w:.2f}%</th>' + "".join(cell(KMCH_GRID[i][j], i, j) for j in range(5)) + "</tr>"
                   for i, w in enumerate(KMCH_WACC))
    n = exno()
    return f'''<figure class="exhibit" id="explorer"><figcaption><b>Exhibit {n}</b>Try the model. Move WACC and the exit multiple to see how the exit-multiple DCF value changes against the base case (12.18% WACC, 14× EV/EBITDA). Values come from the model's own sensitivity table and are shown only as a % change from base, not as a price.</figcaption>
<div class="explorer"><div class="ctrl">
<label for="xw">WACC <output id="ow">12.18%</output></label><input id="xw" type="range" min="0" max="4" step="1" value="2" aria-valuetext="12.18%">
<label for="xe">Exit EV/EBITDA <output id="oe">14×</output></label><input id="xe" type="range" min="0" max="4" step="1" value="2" aria-valuetext="14 times">
<div class="readout mono" id="xr" aria-live="polite">±0.0%</div><small>change in DCF value vs the base case</small>
</div><div class="tbl"><table class="grid5"><caption class="small" style="text-align:left;caption-side:top;padding-bottom:6px">Rows: WACC · Columns: exit EV/EBITDA multiple</caption><thead><tr><th></th>{head}</tr></thead><tbody>{body}</tbody></table></div></div></figure>'''

KMCH_JS = """<script>
(function(){var W=%s,E=%s,G=%s,w=document.getElementById("xw"),e=document.getElementById("xe"),r=document.getElementById("xr");
if(!w)return;function f(v){return Math.abs(v)<0.05?"\\u00b10.0%%":(v>0?"+":"\\u2212")+Math.abs(v).toFixed(1)+"%%"}
function u(){var i=+w.value,j=+e.value,v=G[i][j];document.getElementById("ow").textContent=W[i].toFixed(2)+"%%";document.getElementById("oe").textContent=E[j]+"\\u00d7";
w.setAttribute("aria-valuetext",W[i].toFixed(2)+"%%");e.setAttribute("aria-valuetext",E[j]+" times");
r.textContent=f(v);r.className="readout mono "+(v>0.05?"pos":v<-0.05?"neg":"");
document.querySelectorAll(".grid5 td").forEach(function(t){t.classList.toggle("on",+t.dataset.i===i&&+t.dataset.j===j)})}
w.addEventListener("input",u);e.addEventListener("input",u);
document.querySelectorAll(".grid5 td").forEach(function(t){t.style.cursor="pointer";t.addEventListener("click",function(){w.value=t.dataset.i;e.value=t.dataset.j;u()})});u()})();
</script>""" % (json.dumps(KMCH_WACC), json.dumps(KMCH_EXIT), json.dumps(KMCH_GRID))

# ---------------------------------------------------------------- project page
PROJECTS = []

def project(slug, title, kicker, oneliner, date, status, private, tools, stat_items, sections, depth=1):
    PROJECTS.append(dict(slug=slug, title=title, kicker=kicker, oneliner=oneliner, date=date, status=status,
                         private=private, tools=tools, stat=stat_items[0], home=sections.get("home_stat", stat_items[0])))
    flag = ""
    if sections.get("disclaimer", True):
        flag = '<p class="flag">Educational project · not investment advice · <a href="#disclosure">disclosure</a></p>'
    priv = ('<p class="small">Private system: the code, data and live outputs are not public. '
            'I can walk through it in an interview.</p>') if private else ""
    meta = (f'<dl class="meta"><div><dt>Date</dt><dd>{esc(date)}</dd></div><div><dt>Status</dt><dd>{esc(status)}</dd></div>'
            f'<div><dt>Tools</dt><dd>{" · ".join(esc(t) for t in tools)}</dd></div></dl>')
    body = [f'<article class="cs"><div class="wrap">',
            f'<header class="titleblock"><div><p class="crumbs"><a href="../">Index</a> / <a href="../#work">Work</a> / {esc(slug)}</p>'
            f'<p class="kicker">{esc(kicker)}</p><h1>{esc(title)}</h1>',
            f'<p class="lede">{esc(oneliner)}</p>{flag}</div>',
            f'<aside class="factsheet"><div class="fh"><span>Fact sheet</span><span>{esc(date)}</span></div>{stats(stat_items)}{meta}</aside></header>',
            f'<div class="body">']
    num = 0
    for key, head in [("problem", "The problem"), ("approach", "Approach"), ("how", "How it works"),
                      ("explore", "Try the model"), ("results", "Results"), ("shots", "Exhibits"),
                      ("failed", "What failed, and what I would change"), ("skills", "Skills shown")]:
        if key in sections:
            num += 1
            body.append(f'<section><h2><small>§ {num:02d}</small>{head}</h2><div class="sc">{sections[key]}</div></section>')
    if sections.get("disclaimer", True):
        body.append(f'<section id="disclosure" class="disclosure"><h2>Disclosure</h2><div class="sc"><p>{esc(DISCLAIMER)}</p>{priv}</div></section>')
    elif priv:
        body.append(priv)
    body.append(f'<p class="print-only">Online version: sudhanshu4029-commits.github.io/{slug}/</p>')
    body.append("@@NEXT@@</div></div></article>")
    out = "".join(body)
    k = 0
    while "@N@" in out:
        k += 1
        out = out.replace("@N@", str(k), 1)
    return slug, title, oneliner, out, sections.get("scripts", "")
