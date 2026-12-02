#!/usr/bin/env python3
"""Bygger nettstedet i site/ fra src/.

Kjør:  python3 build.py
Hver side blir én selvstendig HTML-fil med felles stil, meny og skript.
"""
import math
import os
import re
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "site")

# Emnematrisa, i riktig rekkefølge
TOPICS = [
    (1, "Hendelser og sannsynlighet", "Uke 2–3", "WMMY 2.1–2.8",
     "hendelser sannsynlighet venndiagram kombinatorikk betinget bayes uavhengige total"),
    (2, "Stokastiske variabler og fordelinger", "Uke 3", "WMMY kap. 3",
     "stokastisk variabel punktsannsynlighet tetthet kumulativ fordelingsfunksjon kvantil simultan marginal"),
    (3, "Stokastisk simulering", "Uke 4", "Evans og Rosenthal 2.10, 4.5",
     "simulering monte carlo tilfeldige tall invers transformasjon python"),
    (4, "Forventningsverdi og varians", "Uke 4–5", "WMMY 4.1–4.3",
     "forventning varians standardavvik kovarians korrelasjon lineærkombinasjon"),
    (5, "Viktige diskrete fordelinger", "Uke 5–6", "WMMY 5.1–5.2, 5.4–5.6",
     "binomisk geometrisk negativ binomisk poisson poissonprosess bernoulli"),
    (6, "Viktige kontinuerlige fordelinger", "Uke 6–7", "WMMY 6.1–6.4, 6.6–6.7",
     "normalfordeling eksponensial gamma kjikvadrat t-fordeling uniform"),
    (7, "Funksjoner av stokastiske variabler", "Uke 7–8", "WMMY 7.1–7.3, 8.4, 6.5",
     "transformasjon feilforplantning momentgenererende sentralgrenseteoremet normaltilnærming"),
    (8, "Parameterestimering", "Uke 9", "WMMY 9.1–9.5, 1.1–1.7, 8.2–8.3, 8.8, 9.14",
     "estimator forventningsrett sme sannsynlighetsmaksimering rimelighetsfunksjon histogram boksplott"),
    (9, "Konfidens- og prediksjonsintervall", "Uke 10", "WMMY 9.2–9.6, 9.8, 8.5–8.6",
     "konfidensintervall prediksjonsintervall pivot pivotal"),
    (10, "Hypotesetesting", "Uke 11–12", "WMMY 10.1–10.8, 10.10, 16.1 og Ernst",
     "hypotesetest p-verdi type i type ii teststyrke signifikansnivå fortegnstest permutasjonstest t-test"),
    (11, "Enkel lineær regresjon", "Uke 13 og 16", "WMMY 11.1–11.6, 11.10",
     "regresjon minste kvadraters residual residualplott prediksjon"),
]
EXTRA = [  # (fil i src/pages, utfil, menytekst)
    ("fordelinger.html", "fordelinger.html", "Fordelinger"),
]
LINKS = [
    ("https://wiki.math.ntnu.no/tma4245/2026v/eksamenssett", "Tidligere eksamener"),
    ("https://wiki.math.ntnu.no/tma4245/2026v/matrise", "Emnematrisa"),
]

CSS = open(os.path.join(SRC, "style.css"), encoding="utf-8").read()
APP = open(os.path.join(SRC, "app.js"), encoding="utf-8").read()


def page_src(name):
    p = os.path.join(SRC, "pages", name)
    if not os.path.exists(p):
        return None
    html = open(p, encoding="utf-8").read()
    # <!--include:fil--> settes inn fra src/pages/fil
    return re.sub(r"<!--include:([\w.\-]+)-->",
                  lambda m: open(os.path.join(SRC, "pages", m.group(1)), encoding="utf-8").read(), html)


def topic_src(n):
    return page_src(f"tema-{n}.html")


def card_count(html):
    return len(re.findall(r'class="fc"', html or ""))


ICON_SEARCH = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
ICON_COPY = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>'


def sidebar(r, active):
    items = []
    for n, title, uke, pens, kw in TOPICS:
        src = topic_src(n)
        if src:
            cur = ' aria-current="page"' if active == f"tema{n}" else ""
            items.append(
                f'<li><a href="{r}tema/{n}.html" data-topic="{n}" data-cards="{card_count(src)}"{cur}>'
                f'<span class="n">{n}</span><span>{escape(title)}</span><span class="dot"></span></a></li>')
        else:
            items.append(
                f'<li><span class="off" title="Kommer"><span class="n">{n}</span><span>{escape(title)}</span><span></span></span></li>')
    more = []
    cur = ' aria-current="page"' if active == "flashcards.html" else ""
    more.append(f'<li><a href="{r}flashcards.html"{cur}><span class="n"></span><span>Flashcards</span><span></span></a></li>')
    for srcname, outname, label in EXTRA:
        if page_src(srcname):
            cur = ' aria-current="page"' if active == outname else ""
            more.append(f'<li><a href="{r}{outname}"{cur}><span class="n"></span><span>{label}</span><span></span></a></li>')
    for href, label in LINKS:
        more.append(f'<li><a href="{href}"><span class="n"></span><span>{label} ↗</span><span></span></a></li>')
    return (
        f'<aside class="side" id="side" aria-label="Meny">'
        f'<div class="brand"><a href="{r}index.html">TMA4245</a><a class="find" href="{r}index.html#sok" aria-label="Søk i temaene">{ICON_SEARCH}</a></div>'
        f'<small>Statistikk</small>'
        f'<p class="grp">Temaer</p><ul class="nav">{"".join(items)}</ul>'
        f'<p class="grp">Mer</p><ul class="nav">{"".join(more)}</ul>'
        f'<div class="husk"><label for="husk">Husk</label><textarea id="husk" placeholder="Noe du må huske? Skriv det her."></textarea></div>'
        f'</aside>')


def shell(title, main, depth=0, active="", topic=None, js=""):
    r = "../" * depth
    body_topic = f' data-topic="{topic}"' if topic else ""
    return f"""<!DOCTYPE html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#c2410c">
<meta name="apple-mobile-web-app-title" content="Statistikk">
<style>
{CSS}
</style>
</head>
<body{body_topic}>
<div class="top"><a href="{r}index.html">TMA4245</a><button class="btn" id="menuBtn" aria-expanded="false" aria-controls="side">Meny</button></div>
<div class="shell">
{sidebar(r, active)}
<main class="page">
{main}
</main>
</div>
<script>
{APP}
</script>
{('<script>' + js + '</script>') if js else ''}
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js" onload="renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}],ignoredTags:['script','noscript','style','textarea','pre','code','output','svg']}});"></script>
</body>
</html>
"""


def plot_svg():
    """Liten tetthet med histogram, til forsiden."""
    base, top, cx, sd = 250, 40, 205, 52
    f = lambda x: base - (base - top) * math.exp(-((x - cx) ** 2) / (2 * sd * sd))
    curve = " ".join(f"{x},{f(x):.1f}" for x in range(46, 375, 4))
    tail = "M300,250 " + " ".join(f"L{x},{f(x):.1f}" for x in range(300, 375, 4)) + " L372,250 Z"
    jitter = [0.55, 0.9, 1.08, 0.94, 1.04, 0.86, 1.12, 0.7, 0.5]
    bars = ""
    for i, j in enumerate(jitter):
        x = 56 + i * 34
        h = (base - f(x + 15)) * j
        bars += f'<rect x="{x}" y="{base - h:.1f}" width="30" height="{h:.1f}" rx="3" fill="var(--acc)" opacity=".13"/>'
    grid = "".join(f'<line x1="{x}" x2="{x}" y1="30" y2="250" stroke="var(--line)"/>' for x in range(96, 380, 60))
    grid += "".join(f'<line x1="46" x2="380" y1="{y}" y2="{y}" stroke="var(--line)"/>' for y in range(70, 250, 60))
    return (f'<svg viewBox="0 0 400 290" role="img" aria-label="Histogram med normalkurve">'
            f'{grid}{bars}'
            f'<path d="{tail}" fill="var(--acc)" opacity=".28"/>'
            f'<line x1="40" x2="384" y1="250" y2="250" stroke="var(--mute)" opacity=".6"/>'
            f'<line x1="46" x2="46" y1="24" y2="262" stroke="var(--mute)" opacity=".6"/>'
            f'<polyline points="{curve}" fill="none" stroke="var(--acc)" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{f(cx):.1f}" r="7" fill="var(--acc)"/>'
            f'<circle cx="300" cy="{f(300):.1f}" r="7" fill="var(--acc)"/>'
            f'<text x="24" y="34" font-family="Georgia,serif" font-style="italic" font-size="20" fill="var(--mute)">f</text>'
            f'<text x="372" y="280" font-family="Georgia,serif" font-style="italic" font-size="20" fill="var(--mute)">x</text>'
            f'</svg>')


def build_index():
    rows = []
    for n, title, uke, pens, kw in TOPICS:
        k = escape(f"{n} {title} {uke} {pens} {kw}")
        if topic_src(n):
            rows.append(f'<li data-k="{k}"><a href="tema/{n}.html" data-topic="{n}"><small>{uke}</small><b>{escape(title)}</b></a></li>')
        else:
            rows.append(f'<li data-k="{k}"><span class="off"><small>{uke}</small><b>{escape(title)}</b></span></li>')
    for srcname, outname, label in EXTRA:
        if page_src(srcname):
            rows.append(f'<li data-k="{label} alle fordelinger sammenhenger binomisk poisson normal gamma kjikvadrat"><a href="{outname}"><small>Oversikt</small><b>{label}</b></a></li>')
    rows.append('<li data-k="flashcards øving repetisjon alle kort fremgang"><a href="flashcards.html"><small>Øving</small><b>Flashcards</b></a></li>')
    ctx_lines = [
        "TMA4245 Statistikk, NTNU.",
        "Eksamen: skriftlig skoleeksamen, 4 timer. Hjelpemidler: «Tabeller og formler i statistikk» (Akademika) og enkel kalkulator. Første del er korte oppgaver med tallsvar i Inspera, deretter lengre oppgaver på papir.",
        "Lærebok: Walpole, Myers, Myers og Ye, Probability and Statistics for Engineers and Scientists, 9. utgave. I tillegg Evans og Rosenthal (2009) kap. 2.10 og 4.5, og Ernst (2004) kap. 3 og avsnitt 4.2.",
        "",
        "Emnematrisa i rekkefølge:",
    ] + [f"{n}. {t} ({u}): {p}" for n, t, u, p, _ in TOPICS] + [
        "",
        "Den store papiroppgaven følger ofte kjeden: fordelingsfunksjon, simulering, SME, kjikvadrat og pivot, konfidensintervall, prediksjonsintervall.",
        "Mål: A på eksamen.",
    ]
    main = f"""<div class="hero">
<div>
<button class="copy" id="ctx"><i>{ICON_COPY}</i><span>Kopier TMA4245-kontekst til KI</span></button>
<h1 class="display"><span class="code">TMA4245</span> Statistikk</h1>
<input class="search" id="sok" type="search" placeholder="Søk i temaene" aria-label="Søk i temaene">
</div>
<div class="plot" aria-hidden="true">{plot_svg()}</div>
</div>
<section>
<h2>Innhold</h2>
<ul class="rows">{"".join(rows)}</ul>
</section>
<section id="stack">
<h2>STACK</h2>
<p class="stackinfo"><b id="stN">0</b> av 14 gjennomført · <a href="https://stack.math.ntnu.no/course/view.php?id=57">Åpne STACK ↗</a></p>
<div class="stack" role="group" aria-label="STACK-oppgaver gjennomført">{"".join(f'<button class="sb" data-s="{k}" aria-pressed="false" aria-label="STACK {k}">{k}</button>' for k in range(1, 15))}</div>
</section>
<section>
<h2>Eksamensoppskriften</h2>
<p class="chain">Fordelingsfunksjon <b>→</b> simulering <b>→</b> SME <b>→</b> kjikvadrat og pivot <b>→</b> konfidensintervall <b>→</b> prediksjonsintervall</p>
</section>
<a class="cta" id="fortsett" href="tema/1.html">Start med tema 1</a>
<script type="text/plain" id="ctxText">{escape(chr(10).join(ctx_lines))}</script>"""
    return shell("TMA4245 Statistikk", main, 0, "index")


def build_topic(n):
    src = topic_src(n)
    t = TOPICS[n - 1]
    i = n - 1
    prev = TOPICS[i - 1] if i > 0 else None
    nxt = TOPICS[i + 1] if i + 1 < len(TOPICS) else None

    def pl(x, arrow_left):
        if not x:
            return "<span></span>"
        label = f"← Tema {x[0]}" if arrow_left else f"Tema {x[0]} →"
        if topic_src(x[0]):
            return f'<a href="{x[0]}.html"><small>{label}</small>{escape(x[1])}</a>'
        return f'<span><small>{label}</small>{escape(x[1])} (kommer)</span>'

    pager = f'<nav class="pager" aria-label="Forrige og neste tema">{pl(prev, True)}{pl(nxt, False)}</nav>'
    head = (f'<p class="kicker">Tema {n} · {t[2]}</p>'
            f'<h1 class="title">{escape(t[1])}</h1>')
    js_p = os.path.join(SRC, "pages", f"tema-{n}.js")
    js = open(js_p, encoding="utf-8").read() if os.path.exists(js_p) else ""
    main = f'<div class="read">{head}{src}{pager}</div>'
    return shell(f"{t[1]} – TMA4245", main, 1, f"tema{n}", topic=n, js=js)


def build_extra(srcname, outname, label):
    src = page_src(srcname)
    js_p = os.path.join(SRC, "pages", srcname.replace(".html", ".js"))
    js = open(js_p, encoding="utf-8").read() if os.path.exists(js_p) else ""
    return shell(f"{label} – TMA4245", src, 0, outname, js=js)


def build_flashcards():
    groups = [(str(n), t, topic_src(n)) for n, t, *_ in TOPICS] + [("F", "Fordelinger", page_src("fordelinger.html"))]
    cards, rows = [], []
    for key, title, src in groups:
        lines = re.findall(r'^<div class="fc" .*$', src or "", re.M)
        if not lines:
            continue
        for ln in lines:
            cards.append(ln.replace('<div class="fc" ', f'<div class="fc" data-topic="{key}" data-tn="{escape(title)}" ', 1))
        num = key if key != "F" else ""
        rows.append(f'<li data-topic="{key}" data-n="{len(lines)}"><span class="n">{num}</span><span class="tn">{escape(title)}</span>'
                    f'<span class="bar"><span></span></span><span class="cnt">0/{len(lines)}</span>'
                    f'<button class="btn" data-go="{key}">Øv</button></li>')
    opts = "".join(f'<option value="{k}">{escape(t if k == "F" else k + ". " + t)}</option>' for k, t, src in groups if src)
    main = f"""<div class="read">
<p class="kicker">Øving · {len(cards)} kort</p>
<h1 class="title">Flashcards</h1>
</div>
<section id="ov" class="read" style="padding-top:28px">
<div class="ctrls">
<label for="sel">Tema</label><select id="sel"><option value="alle">Alle temaer</option>{opts}</select>
<label class="chk"><input type="checkbox" id="only"> Bare kort jeg ikke kan</label>
<button class="btn" id="shuf">Bland</button>
</div>
<div class="filters" id="tyf" role="group" aria-label="Velg korttype"><button data-f="alle" aria-pressed="true">Alle</button><button data-f="teori" aria-pressed="false">Teori</button><button data-f="forklaring" aria-pressed="false">Forklaring</button><button data-f="formel" aria-pressed="false">Formel</button></div>
<div class="deck free">
<div class="meta"><span class="pos"></span><span class="cnt2"></span></div>
<p class="empty" hidden>Du kan alle kortene i dette utvalget. Velg et annet tema, eller slå av «Bare kort jeg ikke kan».</p>
{chr(10).join(cards)}
<div class="acts"><button class="btn pri show" data-a="show">Vis svar</button><button class="btn" data-a="yes">Kunne det</button><button class="btn" data-a="no">Øv igjen</button><span class="sp"></span><button class="btn" data-a="prev" aria-label="Forrige kort">←</button><button class="btn" data-a="next" aria-label="Neste kort">→</button></div>
</div>
<p class="keys"><span><kbd>Mellomrom</kbd> vis svar, så neste kort</span><span><kbd>K</kbd> kunne det</span><span><kbd>Ø</kbd> øv igjen</span><span><kbd>←</kbd> <kbd>→</kbd> bla</span></p>
</section>
<section id="fremgang">
<h2>Fremgang</h2>
<div class="total"><div><b id="tot">0</b><span id="totOf">av {len(cards)} kort</span></div><div class="bar big"><span id="totBar"></span></div></div>
<div class="types"><div><small>Teori</small><b id="ty-teori">0/0</b></div><div><small>Forklaring</small><b id="ty-forklaring">0/0</b></div><div><small>Formel</small><b id="ty-formel">0/0</b></div></div>
<ul class="prog">{"".join(rows)}</ul>
<p style="margin-top:28px"><button class="btn" id="reset">Nullstill all fremgang</button></p>
</section>"""
    js = open(os.path.join(SRC, "pages", "flashcards.js"), encoding="utf-8").read()
    return shell("Flashcards – TMA4245", main, 0, "flashcards.html", js=js)


FONT_OPTIONS = [
    ("A", "Inter Tight", "Inter+Tight:wght@800", 800, "Moderne og stram"),
    ("B", "Space Grotesk", "Space+Grotesk:wght@700", 700, "Teknisk, litt leken"),
    ("C", "Sora", "Sora:wght@700", 700, "Geometrisk og vennlig"),
    ("D", "Manrope", "Manrope:wght@800", 800, "Rund og ryddig"),
    ("E", "DM Serif Display", "DM+Serif+Display", 400, "Myk, klassisk serif"),
    ("F", "Instrument Serif", "Instrument+Serif", 400, "Elegant og tynn serif"),
]


def build_fonts():
    fam = "&".join(f"family={q}" for _, _, q, _, _ in FONT_OPTIONS)
    cards = "".join(
        f'<div class="fopt"><p class="kicker">{k} · {escape(n)}</p>'
        f'<div style="font-family:\'{n}\',sans-serif;font-weight:{w};font-size:clamp(52px,7vw,88px);line-height:1;letter-spacing:-.02em">Statistikk</div>'
        f'<div style="font-family:\'{n}\',sans-serif;font-weight:{w};font-size:36px;line-height:1.1;margin-top:10px">Hypotesetesting</div>'
        f'<p class="key" style="margin-top:8px">{d}</p></div>'
        for k, n, q, w, d in FONT_OPTIONS)
    main = (f'<link href="https://fonts.googleapis.com/css2?{fam}&display=swap" rel="stylesheet">'
            '<div class="read"><p class="kicker">Velg font</p><h1 class="title">Fonter for titlene</h1>'
            '<p class="core">Brødteksten er den samme. Si fra hvilken bokstav du vil ha.</p></div>'
            f'<div class="fgrid">{cards}</div>')
    return shell("Fonter – TMA4245", main, 0, "fonter.html")


def copy_static():
    import shutil
    d = os.path.join(SRC, "static")
    for f in os.listdir(d):
        shutil.copy(os.path.join(d, f), os.path.join(OUT, f))
        print("kopierte", f)


def write(rel, html):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("skrev", rel)


if __name__ == "__main__":
    write("index.html", build_index())
    for n, *_ in TOPICS:
        if topic_src(n):
            write(f"tema/{n}.html", build_topic(n))
    for srcname, outname, label in EXTRA:
        if page_src(srcname):
            write(outname, build_extra(srcname, outname, label))
    write("flashcards.html", build_flashcards())
    copy_static()
