"""build.py — writes the HERO Palaka website (www.heropalaka.com) into this folder: for small children, so pictures before words.

    python3 build.py

Every page is one screen: logo + name, YouTube and search at the top; kids, parents and settings at the foot, icons only, a circle round the chosen one
(owner, 17 Dec 2026). Change the YouTube link in LINKS below. No tracking, no cookies.
"""
import hashlib
import html
import json
import os
import re

import art
import bank
import pictures
import telugu

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://www.heropalaka.com"

# the YouTube channel – put the real link here (empty = a search for the channel's name)
LINKS = {"channel": "https://www.youtube.com/@heropalakatelugustories"}


def yt():
    return LINKS["channel"] or "https://www.youtube.com/results?search_query=HERO+Palaka+Telugu"


def svg(p, more=""):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"%s>%s</svg>' % (more, p)


IC = {
    "kids": svg('<circle cx="12" cy="12.5" r="8.5"/><path d="M8.5 15q3.5 3.2 7 0M9 11h.01M15 11h.01M10 4.5q2-2.5 4.5-1.5"/>'),
    "parents": svg('<circle cx="8.5" cy="7.5" r="3.2"/><circle cx="17" cy="9.5" r="2.4"/><path d="M2.5 20v-1.5a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5V20M16 14.600h1.600a4 4 0 0 1 4 4V20"/>'),
    "yt": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="5" width="21" height="14.5" rx="4.5" fill="#E62117"/><path d="M10 9v6.500l5.5-3.25z" fill="#fff"/></svg>',
    "set": svg('<circle cx="12" cy="12" r="6.6"/><circle cx="12" cy="12" r="2.6"/><path d="M12 2.800v2.600M12 18.600v2.600M2.8 12h2.600M18.6 12h2.600M5.5 5.500l1.8 1.800M16.7 16.700l1.8 1.800M5.5 18.500l1.8-1.800M16.7 7.300l1.8-1.8"/>'),
    "find": svg('<circle cx="10.5" cy="10.5" r="6.8"/><path d="M15.6 15.6 21 21"/>'),
    "prev": svg('<path d="M15 5l-7 7 7 7"/>'), "next": svg('<path d="M9 5l7 7-7 7"/>'), "up": svg('<path d="M6 15l6-6 6 6"/>'), "again": svg('<path d="M4 12a8 8 0 1 0 2.6-5.900M4 4v4.5h4.5"/>'),
    "close": svg('<path d="M6 6l12 12M18 6L6 18"/>'),
    "lines": svg('<path d="M5 4v16M11 4l8 16"/>'), "curves": svg('<path d="M3 12q3-8 6 0t6 0 6 0"/>'),
    "sound": svg('<path d="M4 10v4h3l5 4V6L7 10zM16 9q2 3 0 6M19 7q3.5 5 0 10"/>'), "picture": svg('<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M7 15l3-4 3 3 2-2 3 3"/>'),
    "colours": svg('<circle cx="8" cy="9" r="4"/><circle cx="16" cy="9" r="4"/><circle cx="12" cy="15.5" r="4"/>'),
    "count": svg('<g fill="currentColor"><circle cx="6.5" cy="7" r="2.6"/><circle cx="15" cy="7" r="2.6"/><circle cx="6.5" cy="16" r="2.6"/></g><path d="M12.5 16h6M15.5 13v6"/>'),
    "shapes": svg('<path d="M8 4l5 8H3z"/><rect x="13" y="13" width="8" height="8" rx="1"/><circle cx="18" cy="6.5" r="3.2"/>'), "shadow": svg('<circle cx="9" cy="10" r="6"/><circle cx="15" cy="14" r="6" fill="currentColor" opacity=".45"/>'),
    "music": svg('<path d="M9 18V6l11-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>'), "book": svg('<path d="M12 6q-4-3-9-1v13q5-2 9 1 4-3 9-1V5q-5-2-9 1zM12 6v13"/>'),
    "cards": svg('<rect x="3" y="4" width="8" height="11" rx="2"/><rect x="13" y="9" width="8" height="11" rx="2"/>'), "paint": svg('<path d="M12 3a9 9 0 1 0 0 18q3 0 2-3t2.5-3H19q2 0 2-3a9 9 0 0 0-9-9z"/><circle cx="8" cy="9" r=".9"/><circle cx="13" cy="7.5" r=".9"/><circle cx="7.5" cy="14" r=".9"/>'),
    "jigsaw": svg('<path d="M4 8h4.5q-1.5-4 1.5-4t1.5 4H16v4.5q4-1.5 4 1.5t-4 1.5V20H4z"/>'), "eye": svg('<path d="M2 12q10-13 20 0-10 13-20 0z"/><circle cx="12" cy="12" r="3"/>'), "ask": svg('<circle cx="12" cy="12" r="9"/><path d="M9 9.5q0-2.700 3-2.700t3 2.700q0 1.700-3 3V14M12 17h.01"/>'),
    "bucket": svg('<path d="M4 8h16l-2 12H6zM5 8q7-9 14 0"/>'), "pencil": svg('<path d="M4 20l1-5L16 4l4 4L9 19z"/>'),
    "lotus": svg('<path d="M12 19q-5-5 0-13 5 8 0 13zM12 19q-8 0-9-8 5 0 7 3M12 19q8 0 9-8-5 0-7 3"/>'), "lamp": svg('<path d="M4 13h16q-1.5 6-8 6t-8-6zM12 10q-3-3 0-7 3 4 0 7z"/>'),
}

# the kids' page: sections, then (icon or letters, short name, link – none = coming soon, key of its stars, how many, words for the search)
SECTIONS = [
    ("English", "#4FA3D9", "#2A78AB", [
        ("lines", "Lines", "/english/tracing/lines/", "lines", 8, "tracing standing sleeping slanting line pattern"), ("curves", "Curves", "/english/tracing/curves/", "curves", 8, "tracing circles zigzag wave pattern"),
        ("A", "ABC", "/english/tracing/capital/", "capital", 26, "capital letters alphabet tracing abcd big"), ("a", "abc", "/english/tracing/small/", "small", 26, "small letters alphabet tracing abcd"),
        ("Aa", "Aa", "/english/tracing/pairs/", "pairs", 52, "capital and small letters together"),
        ("picture", "Words", "/english/words/", "words", 368, "first words animals birds fruits vegetables flowers vehicles body home clothes toys music sports space planets"), ("colours", "Colours", "/english/colours/", "colours", 10, "colors names sort"), ("🌸", "Flowers", "/english/words/#flowers", "", 0, "flowers rose lotus jasmine marigold sunflower"), ("🪐", "Space", "/english/words/#space", "", 0, "planets grahalu sun moon earth mars jupiter saturn space"),
        ("🦁", "Animals", "/english/words/#animals", "", 0, "animals wild farm birds sea"), ("🔎", "Word search", "/english/word-search/", "wsearch", 50, "word search find words grid spelling"),
        ("🔠", "Letter grid", "/play/letter-grid/", "lgrid", 50, "letter grid find letters abc 123 telugu"), ("✍️", "My name", "/english/my-name/", "", 0, "write my name tracing peru"), ("sound", "Phonics", "", "", 0, "letter sounds")]),
    ("Numbers", "#4CAF6A", "#2E7F48", [
        ("123", "123", "/numbers/tracing/digits/", "digits", 10, "numbers tracing 0 9"), ("count", "Count", "/numbers/count/", "count", 20, "counting numbers 1 to 20"),
        ("shapes", "Shapes", "/english/words/#shapes", "", 0, "circle square triangle"), ("shadow", "Shadows", "/play/shadows/", "shadow", 50, "shadow match")]),
    ("Play", "#E86A7A", "#B8404F", [
        ("find", "Find it", "/play/find/", "find", 60, "find seek hidden pictures letters numbers flowers animals look"), ("paint", "Colouring", "/play/colouring/", "paint", 20, "draw colour paint animals coloring"), ("jigsaw", "Puzzle", "/play/puzzle/", "puzzle", 20, "jigsaw animals pieces"),
        ("cards", "Memory", "/play/memory/", "memory", 50, "memory game pairs cards"), ("🤔", "Odd one out", "/play/odd-one-out/", "odd", 50, "odd one out different"),
        ("❓", "What next", "/play/what-next/", "next", 50, "pattern what comes next"), ("👀", "Spot it", "/play/spot/", "spot", 50, "spot the difference"), ("🐰", "Maze", "/play/maze/", "maze", 50, "maze way path"), ("music", "Rhymes", "", "", 0, "songs"), ("book", "Stories", "", "", 0, "picture stories")]),
    ("తెలుగు", "#F0A030", "#9A6200", [
        ("అ", "అ ఆ ఇ", "/telugu/tracing/achulu/", "achulu", 16, "telugu letters aksharalu achulu vowels tracing write"), ("క", "క ఖ గ", "/telugu/tracing/hallulu/", "hallulu", 36, "telugu letters aksharalu hallulu consonants tracing write"), ("కా", "గుణింతాలు", "", "", 0, "telugu guninthalu"), ("sound", "వినండి", "", "", 0, "telugu listen words"),
        ("lotus", "పద్యాలు", "", "", 0, "telugu padyalu slokalu"), ("lamp", "పండుగలు", "", "", 0, "telugu festivals sankranti ugadi diwali")]),
]


def icon(k):
    return IC[k] if k in IC else '<b class="n%d">%s</b>' % (len(k), k)


def sravani():
    """Sravani as drawn (assets/img/sravani-wave.svg – her look never changes), with arms that can rest, wave or clap; site.css moves her."""
    with open(os.path.join(HERE, "assets", "img", "sravani-wave.svg"), encoding="utf-8") as fh:
        t = fh.read()
    t = t[t.index("</style>") + 8:t.rindex("</svg>")]
    t = re.sub(r"<g style='animation:geo[^>]*>", "<g class='eo'>", t)
    t = re.sub(r"<g style='animation:geb[^>]*>", "<g class='eb'>", t)
    arm = re.search(r"<path d='M214,420.*?</g>", t, re.S)      # the hanging arm, and the raised one behind her hair
    left = arm.group(0)[:arm.group(0).index("<g style")]
    t = t.replace(arm.group(0), "<g class='al'>%s</g><g class='ar' transform='translate(600 0) scale(-1 1)'>%s</g>" % (left, left))
    t = re.sub(r" style='[^']*'", "", t)
    sk = "stroke='#C98A5B' stroke-width='36' fill='none' stroke-linecap='round'/>"
    t += ("<g class='hw'><path d='M402,598 Q500,580 512,462' %s<circle cx='513' cy='448' r='25' fill='#C98A5B'/></g>"
          "<g class='cl'><path d='M198,590 Q176,640 274,592' %s<circle cx='280' cy='588' r='24' fill='#C98A5B'/></g><g class='cr'><path d='M402,590 Q424,640 326,592' %s<circle cx='320' cy='588' r='24' fill='#C98A5B'/></g>") % (sk, sk, sk)
    return '<svg class="sv" viewBox="6 70 588 588" aria-hidden="true">%s</svg>' % t.replace("\n", "")


def ver(name):
    with open(os.path.join(HERE, "assets", name), "rb") as fh:
        return "/assets/%s?v=%s" % (name, hashlib.md5(fh.read()).hexdigest()[:8])


HOMEBTN = ('<a class="ico hm" href="/" aria-label="Home – all games"><svg viewBox="0 0 40 40" aria-hidden="true"><rect x="3" y="5" width="34" height="30" rx="6" fill="#B0713A"/>'
           '<rect x="7" y="9" width="26" height="22" rx="3" fill="#22362E"/><path d="M12 22l8-7 8 7M14.5 20.5V27h11v-6.5" fill="none" stroke="#FFD84D" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
           '<path d="M18.5 27v-3.5h3V27" fill="none" stroke="#FFD84D" stroke-width="2.2"/></svg></a>')


def page(path, tab, title, desc, body, app=False, lang="en", pic="home"):
    """One frame for every page. tab: kids | parents | find. A game (app) gets Hero's slate with a house as the first button of its own row:
    the way back to all the games, even where the menu at the foot is out of sight (owner, 18 Dec 2026)"""
    if app:
        body = body.replace('<div class="bar">', '<div class="bar">' + HOMEBTN, 1)
    def on(k):
        return ' aria-current="page"' if k == tab else ""
    return """<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{base}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:site_name" content="HERO Palaka"><meta property="og:url" content="{base}{path}"><meta property="og:image" content="{base}/assets/share/{pic}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFF6DC"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="{css}"></head>
<body{cls}><header class="top"><a class="brand" href="/" aria-label="HERO Palaka – home"><img src="/assets/img/logo-en-96.webp" alt="" width="46" height="46"><span class="word" aria-hidden="true"><i>H</i><i>E</i><i>R</i><i>O</i> <i>Palaka</i></span></a>
<a class="ytb" href="{yt}" data-gate rel="noopener" aria-label="YouTube – HERO Palaka channel">{i_yt}</a><button class="srv" type="button" id="srv" aria-label="Sravani">{srv}</button></header>
<main id="main">{body}</main>
<nav class="dock" aria-label="Menu"><a class="dk" href="/"{c_kids}>{i_kids}<span>Kids</span></a><a class="dk" href="/parents/"{c_parents}>{i_parents}<span>Parents</span></a><a class="ico" href="/search/"{c_find} aria-label="Search">{i_find}</a><button class="ico" type="button" id="cog" aria-label="Settings">{i_set}</button></nav>
<dialog id="hpset" aria-label="Settings"><div class="dh"><h2>Settings</h2><button type="button" class="ico" data-close aria-label="Close">{i_close}</button></div>
<fieldset class="lvl"><legend>Finger path</legend><p>How close to the line your child's finger must stay while writing.</p>{lv}</fieldset>{opts}</dialog>
<dialog id="gate" aria-label="Parents"><div class="dh"><h2>Parents: <b id="gq"></b></h2><button type="button" class="ico" data-close aria-label="Close">{i_close}</button></div>
<div class="gr"><input id="ga" inputmode="numeric" autocomplete="off" aria-label="Answer"><button type="button" class="ico go" id="gok" aria-label="OK">{i_next}</button></div></dialog>
<script src="{js}"></script>
</body></html>
""".format(lang=lang, pic=pic, title=html.escape(title), desc=html.escape(desc), base=BASE, path=path, body=body, srv=sravani(), yt=yt(), css=ver("site.css"), js=ver("site.js"), cls=' class="app"' if app else "",
           c_kids=on("kids"), c_parents=on("parents"), c_find=on("find"), i_close=IC["close"], i_next=IC["next"], i_yt=IC["yt"], i_find=IC["find"], i_kids=IC["kids"], i_parents=IC["parents"], i_set=IC["set"],
           opts="".join('<label class="opt"><span><b>%s</b><small>%s</small></span><input type="checkbox" role="switch" data-k="%s"></label>' % (t, d, k) for k, t, d in (
               ("voice", "Voice", "Says the letters, numbers and words aloud."), ("sound", "Sounds", "The small ting when something is right."),
               ("demo", "Show how to write", "A finger writes the letter once, then your child tries."), ("arrows", "Arrows", "Little arrows on the letter show which way to go."),
               ("cheer", "Sravani cheers", "She claps when your child gets it right."), ("ytLock", "Lock YouTube", "Off: the YouTube button opens our channel. On: a small sum for parents comes first."))),
           lv="".join('<label><input type="radio" name="lvl" value="%s"><span><svg viewBox="0 0 80 34" aria-hidden="true"><path d="M8 17H72" stroke="#BFDDF3" stroke-width="%d" stroke-linecap="round"/><path d="%s" fill="none" stroke="#F08C1A" stroke-width="3" stroke-linecap="round"/></svg><b>%s</b><small>%s</small></span></label>' % x for x in (
               ("easy", 28, "M8 17Q20 2 32 18T56 20T72 14", "Easy", "Age 2–3. Going outside a little is fine."), ("normal", 18, "M8 17Q20 8 32 18T56 19T72 16", "Normal", "Age 4–5. Stay near the line."), ("hard", 8, "M8 17Q20 14 32 17T56 18T72 17", "Neat", "Age 5+. Stay on the line."))))


def circle(it):
    ic, name, url, key, n, _w = it
    if not url:
        return '<span class="it soon" aria-label="%s – coming soon"><i>%s</i><span>%s</span></span>' % (name, icon(ic), name)
    return '<a class="it" href="%s"%s><i>%s</i><span>%s</span></a>' % (url, ' data-prog="%s/%d"' % (key, n) if key else "", icon(ic), name)


def hello():
    """the top of the first page: Hero's slate shows every game we have, one by one (site.js turns them, and nudges that game's icon below lights up); a crayon line"""
    items = {x[0]: x[4] for x, _b in SETS}
    Y, C, P = "#FFD84D", "#8FE3FF", "#FF9CC6"

    def wr(strokes, colour, k, x, y, t0=.15):      # our own tracing strokes, written on the slate
        return '<g transform="translate(%g %g) scale(%g)" stroke="%s" stroke-width="%.1f">%s</g>' % (x, y, k, colour, 6.5 / k if k > .4 else 5 / k, "".join('<path class="dr" pathLength="1" d="%s" style="--t:%.2fs"/>' % (d, t0 + n * .4) for n, d in enumerate(strokes)))

    def pop(inner, t):
        return '<g class="po" style="--t:%.2fs">%s</g>' % (t, inner)
    pics = {a["n"]: a["s"] for a in art.animals()}
    flower = re.sub(r'data-c="[^"]*" fill="[^"]*"', 'fill="#fff"', pics["Flower"])
    n = iter(range(99))
    filled = re.sub(r'<g class="r" data-c="[^"]*"', lambda m: '<g class="fi" style="--t:%.2fs"' % (.5 + next(n) * .16), pics["Flower"])
    box = '<svg x="18" y="20" width="64" height="60" viewBox="0 0 200 188" preserveAspectRatio="xMidYMid slice">%s</svg>'
    knob = "V70Q126 62 126 94Q126 126 100 118V200"
    half = '<clipPath id="%s"><path d="%s"/></clipPath><g class="%s"><g clip-path="url(#%s)">%s</g><path d="M100 0%s" stroke="#fff" stroke-width="4"/></g>'
    puz = half % ("hpa", "M0 0H100%sH0Z" % knob, "pa", "hpa", pics["Elephant"], knob) + half % ("hpb", "M200 0H100%sH200Z" % knob, "pb", "hpb", pics["Elephant"], knob)
    apple = '<g transform="translate(%d 52) scale(.78)"><path d="M0-9C-5-14-14-11-13-1C-12 8-5 13 0 10C5 13 12 8 13-1C14-11 5-14 0-9Z" fill="#E8445A"/><path d="M0-9Q0-15 5-17" stroke="#8A5733" stroke-width="3"/></g>'
    sc = [("capital", "/english/tracing/capital/", wr(items["capital"][0]["s"], Y, .6, 20, 20)),
          ("words", "/english/words/", pop('<text x="50" y="66" font-size="46" text-anchor="middle" fill="#fff">🐄</text>', .1)),
          ("digits", "/numbers/tracing/digits/", "".join(wr(items["digits"][d]["s"], C, .34, 9 + k * 24, 33, .1 + k * .5) for k, d in enumerate((1, 2, 3)))),
          ("puzzle", "/play/puzzle/", box % puz),
          ("curves", "/english/tracing/curves/", wr(["M8 50Q22 10 36 50T64 50T92 50"], P, .64, 18, 18)),
          ("count", "/numbers/count/", "".join(pop(apple % x, .1 + k * .45) for k, x in enumerate((27, 50, 73)))),
          ("small", "/english/tracing/small/", wr(items["small"][0]["s"], Y, .6, 20, 12)),
          ("paint", "/play/colouring/", box % (flower + filled)),
          ("lines", "/english/tracing/lines/", wr(["M30 16V84", "M54 16L82 84"], C, .6, 17, 20)),
          ("colours", "/english/colours/", "".join(pop('<circle cx="%d" cy="%d" r="13" fill="%s"/>' % q, .1 + k * .4) for k, q in enumerate(((36, 40, "#E53935"), (64, 40, "#FFD21F"), (50, 62, "#1E7BE0"))))),
          ("pairs", "/english/tracing/pairs/", wr(items["capital"][0]["s"], Y, .46, 10, 27) + wr(items["small"][0]["s"], P, .46, 44, 21, 1.1)),
          ("achulu", "/telugu/tracing/achulu/", wr(items["achulu"][0]["s"], Y, .62, 19, 19))]
    g = "".join('<g class="sc%s" data-k="%s" data-u="%s">%s</g>' % ("" if k else " on", key, u, b) for k, (key, u, b) in enumerate(sc))
    beads = "".join('<circle cx="%d" cy="8" r="4.4" fill="%s"/><circle cx="%.1f" cy="6.6" r="1.3" fill="#fff" opacity=".65"/>' % (x, c, x - 1.3) for x, c in (
        (22, "#E8445A"), (31, "#F79A1E"), (40, "#FFD23D"), (60, "#2FB463"), (69, "#2C8CEB"), (78, "#8E44D9")))
    slate = ('<svg viewBox="-3 -6 106 104" aria-hidden="true"><defs><linearGradient id="wd" x2="0" y2="1"><stop stop-color="#D08F4E"/><stop offset=".5" stop-color="#B0713A"/><stop offset="1" stop-color="#8F5527"/></linearGradient>'
             '<linearGradient id="st" x2=".6" y2="1"><stop stop-color="#34534A"/><stop offset="1" stop-color="#1B2E27"/></linearGradient></defs>'
             '<rect x="0" y="-3" width="100" height="96" rx="12" fill="#6E3F1B"/><rect x="0" y="-5" width="100" height="95" rx="12" fill="url(#wd)"/><path d="M11 -2.500H89" stroke="#F3C992" stroke-width="1.600" stroke-linecap="round" opacity=".8"/>'
             '<g stroke="#7A4820" stroke-width=".8" fill="none" opacity=".4"><path d="M4 28q3 14 0 30M96 24q-3 16 0 34M18 87.500q20-2 44 0"/></g>'
             '<rect x="14" y="3" width="72" height="10" rx="5" fill="#5A3314"/><path d="M15 8H85" stroke="#E8D2AE" stroke-width="1.200"/>%s'
             '<rect x="8.500" y="16" width="83" height="69" rx="7" fill="#5A3314"/><rect x="10" y="17.500" width="80" height="66" rx="6" fill="url(#st)"/><path d="M18 76q14-9 30-4M60 27q12-4 22 2" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".045"/>'
             '<g fill="none" stroke-linecap="round" stroke-linejoin="round">%s</g>'
             '<g transform="rotate(-14 84 90)"><rect x="72" y="87" width="22" height="6.500" rx="3" fill="#C9C2B2"/><rect x="72" y="85.500" width="22" height="6.500" rx="3" fill="#FFFDF6"/></g></svg>') % (beads, g)
    slate = re.sub(r"(\.\d)00\b", r"\1", slate)
    return ('<div class="hi"><a class="hs" href="%s" aria-label="Play">%s</a><p class="ht">Learn with <span class="word"><i>H</i><i>E</i><i>R</i><i>O</i> <i>Palaka</i></span> and Sravani!</p>'
            '<div class="hp"><p>Write ABC, అ ఆ ఇ and numbers, count, learn first words and colours, paint and solve puzzles.</p><p><b>Ages 2–6</b><b>Free forever</b><b>No sign-ups</b></p></div></div>'
            '<div class="crayon" aria-hidden="true"><i></i><svg viewBox="0 0 40 40"><g stroke="#3A2A26" stroke-width="2.5" stroke-linejoin="round"><path d="M3 37L8 23L17 32Z" fill="#FFE0BD"/><path d="M8 23L27 4L36 13L17 32Z" fill="#F7861B"/><path d="M3 37L5 31L9 35Z" fill="#3A2A26"/></g></svg></div>') % (sc[0][1], slate)


def home():
    b = '<div class="in"><h1 class="sr">HERO Palaka – learning games for kids</h1>' + hello() + "".join(
        '<section style="--k:%s;--kd:%s"><h2>%s<button type="button" class="pal %s" aria-label="%s">%s</button></h2><div class="g">%s</div></section>' % (c, d, t, f, f, art.FRIENDS[f], "".join(circle(x) for x in its)) for (t, c, d, its), f in zip(SECTIONS, ("sun", "fish", "balloon", "kite"))) + "</div>"
    return page("/", "kids", "HERO Palaka – free Telugu, ABC and number games for kids",
                "పిల్లలకు తెలుగు అక్షరాలు (అ ఆ ఇ, క ఖ గ), ABC, 123: trace letters with a finger, count, colour and solve puzzles. Ages 2–6. Free, no sign-ups.", b)


# ───────── tracing: 5 sets (owner, 15 Dec 2026) – strokes are SVG paths in a 100×100 box, in writing order ─────────
CAP_LINES = [(10, 0), (50, 1), (90, 0)]
SMALL_LINES = [(10, 0), (44, 1), (78, 0), (98, 1)]
LINES = [("Standing line", ["M50 10 L50 90"], "Start at the top, go down"), ("Sleeping line", ["M10 50 L90 50"], "Left to right"),
         ("Slanting line", ["M25 10 L75 90"], "Top to bottom"), ("Slanting line", ["M75 10 L25 90"], "Top to bottom"),
         ("Plus", ["M50 15 L50 85", "M15 50 L85 50"], ""), ("Cross", ["M20 20 L80 80", "M80 20 L20 80"], ""),
         ("Steps", ["M15 20 L15 45 L45 45 L45 70 L75 70 L75 92"], ""), ("Square", ["M25 20 L25 80 L75 80 L75 20 L25 20"], "")]
CURVES = [("Left curve", ["M65 10 Q10 50 65 90"], ""), ("Right curve", ["M35 10 Q90 50 35 90"], ""),
          ("Cup curve", ["M15 30 Q50 105 85 30"], ""), ("Hill curve", ["M15 75 Q50 -5 85 75"], ""),
          ("Circle", ["M50 12 A32 38 0 1 0 50 88 A32 38 0 1 0 50 12"], "Start at the top, go round"),
          ("Zigzag", ["M8 30 L27 70 L46 30 L65 70 L84 30"], ""), ("Wave", ["M8 50 Q19 25 30 50 T52 50 T74 50 T96 50"], ""),
          ("Spiral", ["M50 50 Q58 50 58 42 Q58 32 48 32 Q36 32 36 46 Q36 64 54 64 Q74 64 74 44 Q74 20 50 20"], "")]
CAPS = {"A": ["M50 10 L20 90", "M50 10 L80 90", "M32 60 L68 60"], "B": ["M25 10 L25 90", "M25 10 L55 10 Q75 10 75 30 Q75 50 55 50 L25 50", "M25 50 L58 50 Q80 50 80 70 Q80 90 58 90 L25 90"],
        "C": ["M78 25 A35 40 0 1 0 78 75"], "D": ["M25 10 L25 90", "M25 10 L45 10 Q80 10 80 50 Q80 90 45 90 L25 90"],
        "E": ["M25 10 L25 90", "M25 10 L75 10", "M25 50 L65 50", "M25 90 L75 90"], "F": ["M25 10 L25 90", "M25 10 L75 10", "M25 50 L65 50"],
        "G": ["M78 25 A35 40 0 1 0 80 65 L80 52 L58 52"], "H": ["M25 10 L25 90", "M75 10 L75 90", "M25 50 L75 50"],
        "I": ["M50 10 L50 90", "M30 10 L70 10", "M30 90 L70 90"], "J": ["M40 10 L80 10", "M62 10 L62 70 Q62 90 42 90 Q26 90 24 74"],
        "K": ["M25 10 L25 90", "M75 10 L25 55", "M38 45 L78 90"], "L": ["M25 10 L25 90 L75 90"],
        "M": ["M20 10 L20 90", "M20 10 L50 60 L80 10 L80 90"], "N": ["M25 10 L25 90", "M25 10 L75 90 L75 10"],
        "O": ["M50 10 A30 40 0 1 0 50 90 A30 40 0 1 0 50 10"], "P": ["M25 10 L25 90", "M25 10 L55 10 Q78 10 78 30 Q78 50 55 50 L25 50"],
        "Q": ["M50 10 A30 40 0 1 0 50 90 A30 40 0 1 0 50 10", "M58 68 L80 92"], "R": ["M25 10 L25 90", "M25 10 L55 10 Q78 10 78 30 Q78 50 55 50 L25 50", "M45 50 L78 90"],
        "S": ["M76 22 Q70 10 50 10 Q24 10 24 30 Q24 48 50 50 Q76 52 76 70 Q76 90 50 90 Q28 90 22 78"], "T": ["M20 10 L80 10", "M50 10 L50 90"],
        "U": ["M25 10 L25 65 Q25 90 50 90 Q75 90 75 65 L75 10"], "V": ["M20 10 L50 90 L80 10"],
        "W": ["M12 10 L30 90 L50 35 L70 90 L88 10"], "X": ["M22 10 L78 90", "M78 10 L22 90"],
        "Y": ["M22 10 L50 50", "M78 10 L50 50", "M50 50 L50 90"], "Z": ["M22 10 L78 10 L22 90 L78 90"]}
BOWL = "M68 52 Q60 44 48 44 Q28 44 28 61 Q28 78 48 78 Q60 78 68 70"
SMALLS = {"a": ["M68 52 Q60 44 48 44 Q28 44 28 61 Q28 78 48 78 Q60 78 68 70 L68 44 L68 78"], "b": ["M30 10 L30 78 L30 62 Q34 44 50 44 Q70 44 70 61 Q70 78 50 78 Q38 78 30 72"],
          "c": ["M68 50 Q60 44 50 44 Q30 44 30 61 Q30 78 50 78 Q60 78 68 72"], "d": ["M68 52 Q60 44 48 44 Q28 44 28 61 Q28 78 48 78 Q60 78 68 70 L68 10 L68 78"],
          "e": ["M30 61 L70 61 Q70 44 50 44 Q30 44 30 61 Q30 78 50 78 Q62 78 68 72"], "f": ["M66 16 Q60 10 52 10 Q40 10 40 24 L40 78", "M28 44 L56 44"],
          "g": ["M68 52 Q60 44 48 44 Q28 44 28 61 Q28 78 48 78 Q60 78 68 70 L68 44 L68 88 Q68 98 50 98 Q36 98 30 92"], "h": ["M30 10 L30 78 L30 58 Q36 44 50 44 Q68 44 68 58 L68 78"],
          "i": ["M50 44 L50 78", "M50 27 L50 31"], "j": ["M55 44 L55 88 Q55 98 42 98 Q32 98 28 92", "M55 27 L55 31"],
          "k": ["M30 10 L30 78", "M66 44 L32 64 L68 78"], "l": ["M50 10 L50 78"],
          "m": ["M22 44 L22 78 L22 56 Q26 44 37 44 Q50 44 50 56 L50 78 L50 56 Q52 44 64 44 Q78 44 78 56 L78 78"],
          "n": ["M30 44 L30 78 L30 58 Q36 44 50 44 Q68 44 68 58 L68 78"], "o": ["M50 44 Q30 44 30 61 Q30 78 50 78 Q70 78 70 61 Q70 44 50 44"],
          "p": ["M30 44 L30 98 L30 62 Q34 44 50 44 Q70 44 70 61 Q70 78 50 78 Q38 78 30 72"], "q": ["M68 52 Q60 44 48 44 Q28 44 28 61 Q28 78 48 78 Q60 78 68 70 L68 44 L68 98"],
          "r": ["M34 44 L34 78 L34 60 Q40 44 54 44 Q62 44 66 48"], "s": ["M66 48 Q60 44 50 44 Q34 44 34 53 Q34 61 50 61 Q66 61 66 70 Q66 78 50 78 Q38 78 32 73"],
          "t": ["M48 18 L48 72 Q48 78 56 78 Q62 78 66 74", "M32 44 L64 44"], "u": ["M30 44 L30 64 Q30 78 48 78 Q68 78 68 62 L68 44 L68 78"],
          "v": ["M28 44 L50 78 L72 44"], "w": ["M16 44 L32 78 L50 50 L68 78 L84 44"],
          "x": ["M30 44 L70 78", "M70 44 L30 78"], "y": ["M28 44 L50 78", "M72 44 L44 98"], "z": ["M30 44 L70 44 L30 78 L70 78"]}
WORDS = dict(zip("abcdefghijklmnopqrstuvwxyz", "apple ball cat dog egg fish goat hat ink jug kite lion mango nest orange parrot queen rabbit sun tiger umbrella van watch box yak zebra".split()))
TIPS = {  # how to say it while the child writes – our own words
    "Standing line": "Start at the top, go straight down.", "Sleeping line": "Start at the left, go straight across.",
    "Slanting line": "Start at the top, slide down at a slant.", "Plus": "Down first, then across.", "Cross": "Two slides from the top: one each way.",
    "Steps": "Down, across, down, across – one line.", "Square": "Down, across, up, back – one line, back to the start.",
    "Left curve": "Start at the top, bend round to the left, end at the bottom.", "Right curve": "Start at the top, bend round to the right, end at the bottom.",
    "Cup curve": "Down into the cup and up the other side.", "Hill curve": "Up over the hill and down the other side.",
    "Circle": "Start at the top, go round to the left, all the way back to the top.", "Zigzag": "Down, up, down, up – sharp corners.",
    "Wave": "Over and under, like water.", "Spiral": "Start in the middle and go round and round, getting bigger.",
    "A": "From the top: slide down left. Back to the top: slide down right. Then across the middle.", "B": "Big line down. Back to the top: a small bump to the middle, then a bigger bump to the bottom.",
    "C": "Start near the top right, curve round to the left, stop at the bottom right.", "D": "Big line down. Back to the top: one big curve round to the bottom.",
    "E": "Big line down, then three lines across: top, middle, bottom.", "F": "Big line down, then two lines across: top and middle.",
    "G": "Curve round like a C, go up a little, then a short line in.", "H": "Line down, another line down, then across the middle.",
    "I": "Line down the middle, then across the top and across the bottom.", "J": "Across the top, then down and curl round at the bottom.",
    "K": "Big line down. Then slant in to the middle and slant out to the bottom – one line.", "L": "Line down, then across the bottom – no lifting.",
    "M": "Big line down. Back to the top: slide down to the middle, up to the top, and big line down.", "N": "Big line down. Back to the top: slide down, then straight up.",
    "O": "Start at the top, go round to the left, all the way back to the top.", "P": "Big line down. Back to the top: a bump to the middle.",
    "Q": "Round like an O, then a little line out at the bottom.", "R": "Big line down, a bump to the middle, then a slant to the bottom.",
    "S": "Start at the top right: curve left, then curve right – like a snake.", "T": "Across the top, then a line down the middle.",
    "U": "Down, curve round at the bottom, and up.", "V": "Slide down, slide up – one line.", "W": "Down, up, down, up – one line.",
    "X": "Two slides from the top that cross in the middle.", "Y": "Two short slides that meet in the middle, then a line down.", "Z": "Across, slide back down, across – one line.",
    "a": "Start like a c, go up, come straight down – one line.", "b": "Tall line down, back up, round the tummy – one line.",
    "c": "Start just under the top line, curve round to the left and stop.", "d": "Start like a c, go up tall, come back down – one line.",
    "e": "Across the middle, then curve round like a c.", "f": "Start with a hook at the top, come down, then a little line across.",
    "g": "Start like a c, go up, come down below the line and curl.", "h": "Tall line down, back up and over the hill – one line.",
    "i": "Small line down, then the dot on top.", "j": "Down below the line and curl, then the dot on top.",
    "k": "Tall line down. Then in and out – one line.", "l": "One tall line down.",
    "m": "Down, up and over one hill, up and over the second hill – one line.", "n": "Down, back up and over the hill – one line.",
    "o": "Start at the top, go round to the left, all the way back.", "p": "Down below the line, back up, round the tummy – one line.",
    "q": "Start like a c, go up, come down below the line.", "r": "Down, back up and a little bend over.",
    "s": "Start at the top: curve left, then curve right – a little snake.", "t": "Tall-ish line down with a curl, then a line across.",
    "u": "Down, round the bottom, up, and straight down – one line.", "v": "Slide down, slide up – one line.",
    "w": "Down, up, down, up – one line.", "x": "Two slides that cross.", "y": "A short slide in, then a long slide down below the line.",
    "z": "Across, slide back down, across – one line.",
}
GROWN = {  # what each level is about, for grown-ups, below the game
    "lines": ("Lines come before letters. Every letter is made of straight lines and curves, so children first practise the main moves: "
              "down from the top, across from the left, and slants. Starting at the top and moving down or left-to-right is the habit that later makes writing smooth."),
    "curves": ("Curves and circles prepare the hand for round letters. The circle starts at the top and goes round to the left (anticlockwise) – "
               "the same movement used later in c, a, d, g, o and q."),
    "capital": ("Every capital starts at the top. Most start with a big line down; letters like C, O, G, S and Q start with a curve near the top. "
                "Say the short line under the slate while your child traces – the same words each time help the movement stick."),
    "pairs": ("Each letter comes twice: first the capital, then the small one. Seeing both shapes one after the other helps children link them – "
              "the same sound, two ways to write it. Capitals start at the top; small letters follow their families (c-shaped, down-up-over, slides)."),
    "small": ("We teach small letters in families that move the same way: "
              "<b>c a d g o q</b> start like a c just under the top line and go round to the left; "
              "<b>b h m n p r</b> go down first, back up and over – without lifting the pencil; "
              "<b>v w x y z</b> are made of slides. Because b starts with a line and d starts with a curve, children are less likely to mix them up."),
}
SOURCES = [("Handwriting Without Tears – print letter groups (Learning Without Tears)", "https://legacyd7.lwtears.com/sites/default/files/Print_Letter_Group_Posters_10162018.pdf"),
           ("Oak National Academy (UK) – formation of c, a, d, o, g and q", "https://www.thenational.academy/teachers/programmes/english-primary-ks1/units/pre-cursive-lower-case-letters-or-lower-case-letters-revision-488/lessons/formation-of-c-a-d-o-g-and-q")]

TRACE_PAGES = [  # slug, tab label, title, lead, items, guide lines
    ("lines", "1 Lines", "Lines", "Standing, sleeping and slanting lines – the first step to writing.",
     [{"n": n, "s": st, "svg": 1, "say": n} for k, (n, st, _h) in enumerate(LINES)], []),
    ("curves", "2 Curves", "Curves & Circles", "Curves, circles, zigzags, waves and a spiral.",
     [{"n": n, "s": st, "svg": 1, "say": n} for k, (n, st, _h) in enumerate(CURVES)], []),
    ("capital", "3 ABC", "Capital Letters", "Trace A to Z. Start where Hero sits, follow the arrows.",
     [{"n": L, "s": st, "c": L, "say": "%s. %s for %s" % (L, L, WORDS[L.lower()])} for L, st in CAPS.items()], CAP_LINES),
    ("small", "4 abc", "Small Letters", "Trace a to z on the lines, like in a notebook.",
     [{"n": L, "s": st, "c": L, "say": "%s. %s for %s" % (L, L, WORDS[L])} for L, st in SMALLS.items()], SMALL_LINES),
    ("pairs", "5 Aa", "Big and Small Together", "A then a, B then b … each letter in both its shapes.",
     [x for L in CAPS for x in ({"n": L, "s": CAPS[L], "c": L, "kind": "Capital", "lines": [list(y) for y in CAP_LINES], "say": "Capital %s" % L},
                                {"n": L.lower(), "s": SMALLS[L.lower()], "c": L.lower(), "kind": "Small", "lines": [list(y) for y in SMALL_LINES], "say": "Small %s. %s for %s" % (L.lower(), L.lower(), WORDS[L.lower()])})], []),
]


# ───────── Numbers (owner, 15 Dec 2026): 0–9 on the same tracing road, and a counting game ─────────
DIGITS = {"0": ["M50 10 A28 40 0 1 0 50 90 A28 40 0 1 0 50 10"], "1": ["M36 24 L50 10 L50 90"],
          "2": ["M28 28 Q32 10 50 10 Q72 10 72 30 Q72 46 28 90 L74 90"],
          "3": ["M28 20 Q40 10 52 10 Q72 10 72 28 Q72 48 50 48 Q74 48 74 70 Q74 90 50 90 Q34 90 26 80"],
          "4": ["M44 10 L28 62 L76 62", "M62 30 L62 90"],
          "5": ["M32 10 L30 46 Q40 40 50 40 Q74 40 74 64 Q74 90 50 90 Q34 90 26 80", "M32 10 L72 10"],
          "6": ["M66 14 Q56 10 50 10 Q26 12 26 56 Q26 90 50 90 Q74 90 74 68 Q74 46 50 46 Q30 46 27 62"],
          "7": ["M26 10 L74 10 L40 90"],
          "8": ["M50 10 Q28 10 28 28 Q28 46 50 50 Q74 54 74 70 Q74 90 50 90 Q26 90 26 70 Q26 54 50 50 Q72 46 72 28 Q72 10 50 10"],
          "9": ["M72 28 Q70 10 50 10 Q28 10 28 30 Q28 50 50 50 Q70 50 72 32 L72 90"]}
NUM_WORDS = "zero one two three four five six seven eight nine".split()
TIPS.update({"0": "Start at the top, go round to the left, all the way back.", "1": "A little slant up to the top, then straight down.",
             "2": "Round the top like a hook, slide down, then across the bottom.", "3": "Round to the middle, round again to the bottom.",
             "4": "Down and across, then a line down through it.", "5": "Down, round the tummy; then a hat on top.",
             "6": "Down round the big curve, close the loop at the bottom.", "7": "Across the top, then a long slide down.",
             "8": "From the top: like an S down, then back up to the top – one line.", "9": "Round to the left like a small circle, then straight down."})
GROWN["digits"] = ("Numbers are written from the top, like letters. Say the short line under the slate while your child traces. "
                   "Once a number is easy, count real things together – spoons, steps, buttons – and write the number.")
NUMBER_PAGES = [("digits", "Numbers 0–9", "Numbers 0–9", "Trace 0 to 9. Start where Hero sits, follow the road.",
                 [{"n": d, "s": st, "c": d, "say": "%s. %s" % (d, NUM_WORDS[int(d)])} for d, st in DIGITS.items()], CAP_LINES)]
# ───────── తెలుగు (owner, 17 Dec 2026): అ … అః on the same road; the letters are drawn in telugu.py ─────────
GROWN["achulu"] = ("Telugu letters are round, so most are written in one go, without lifting the finger. Curves and circles first make them easier. "
                   "Say the letter and its word together: అ – అమ్మ, ఆ – ఆవు. People write a few letters in slightly different ways; if your family or school does it another way, follow that.")
GROWN["hallulu"] = ("First the round body of the letter, then the tick on top (తలకట్టు), then any small mark below. Many letters share one body: ద ధ థ, ప ఫ, న స – teach those together. "
                    "ఙ, ఞ and ఱ are rarely used today; leave them for later.")
TELUGU_PAGES = [("achulu", "అ ఆ ఇ", "అ ఆ ఇ – Telugu Vowels", "Trace the 16 Telugu vowels, అ to అః. Start where Hero sits, follow the arrows.", telugu.ACHULU, []),
                ("hallulu", "క ఖ గ", "క ఖ గ – Telugu Consonants", "Trace the 36 Telugu consonants, క to ఱ. Start where Hero sits, follow the arrows.", telugu.HALLULU, [])]


# ───────── the game pages: the slate fills the screen, two rows at the foot ─────────
SETS = [(x, "/english/tracing/") for x in TRACE_PAGES] + [(x, "/numbers/tracing/") for x in NUMBER_PAGES] + [(x, "/telugu/tracing/") for x in TELUGU_PAGES]      # in the order children meet them
SETIC = {"lines": "lines", "curves": "curves", "capital": "A", "small": "a", "pairs": "Aa", "digits": "1", "achulu": "అ", "hallulu": "క"}
AFTER = {"digits": "/numbers/count/", "hallulu": "/play/colouring/"}      # where the trophy leads, when it is not the next set

SEO = {  # what parents type into a search → title, description
    "lines": ("Line tracing for kids – standing, sleeping, slanting lines", "Pre-writing practice: trace standing, sleeping and slanting lines with a finger. A free online game for ages 2–4, with printable worksheets."),
    "curves": ("Curves and pattern tracing for kids", "Trace curves, circles, zigzags and waves with a finger before learning letters. A free online game for ages 2–5, with printable worksheets."),
    "capital": ("ABC tracing game – capital letters A to Z", "Trace capital letters A to Z with a finger: arrows show where to start and which way to go. A free online ABC game, with printable worksheets."),
    "small": ("abc tracing game – small letters a to z", "Trace small letters a to z with a finger, on lines like a notebook. A free online game for kids, with printable worksheets."),
    "pairs": ("Capital and small letters tracing – Aa to Zz", "A then a, B then b: trace each letter in both its shapes. A free online game for kids, with printable worksheets."),
    "digits": ("Number tracing 0 to 9 for kids", "Trace numbers 0 to 9 with a finger: arrows show the way. A free online 123 game for kids, with printable worksheets."),
    "achulu": ("తెలుగు అచ్చులు అ ఆ ఇ ఈ – Telugu vowels tracing game", "అ నుండి అః వరకు 16 అచ్చులు వేలితో రాయడం నేర్చుకోండి. Trace the Telugu varnamala vowels (achulu) online, free; worksheets PDF too."),
    "hallulu": ("తెలుగు హల్లులు క ఖ గ ఘ – Telugu consonants tracing game", "క నుండి ఱ వరకు 36 హల్లులు వేలితో రాయడం నేర్చుకోండి. Trace the Telugu aksharalu (hallulu) online, free; worksheets PDF too."),
}


def share(path, text):
    return '<button type="button" class="pb" data-share="%s%s" data-text="%s">Share</button>' % (BASE, path, html.escape(text))


def telugu_sheets():
    """the page for parents and teachers: all 52 letters to print (the PDFs are written by make_media.py)"""
    def letters(url, its, src):
        return '<div class="ltr big">%s</div>' % "".join('<a href="%s#%d"%s>%s</a>' % (url, k, ' title="%s"' % w[1] if w[1] else "", it["n"]) for k, (it, w) in enumerate(zip(its, src)))

    def pdf(name, text, pages):
        return '<a class="dl" href="/assets/pdf/%s.pdf" target="_blank" rel="noopener"><b>%s</b><span>PDF · %d pages</span></a>' % (name, text, pages)
    b = """<div class="in txt"><h1>తెలుగు అక్షరాలు – వర్క్‌షీట్లు<br>Telugu alphabet tracing worksheets</h1>
<section class="card"><p>52 అక్షరాలు, A4 సైజులో. ప్రతి అక్షరం ఎక్కడ మొదలుపెట్టాలో చుక్క చూపిస్తుంది; పక్కన నాలుగు సార్లు రాయవచ్చు.</p><p>All 52 Telugu letters for tracing: a dot shows where each line starts, then four to trace. Free to print for home and school.</p>%s%s%s%s</section>
<section class="card"><h2>అచ్చులు – 16 vowels (achulu)</h2><p>Tap a letter to write it on the screen with a finger.</p>%s</section>
<section class="card"><h2>హల్లులు – 36 consonants (hallulu)</h2><p>Tap a letter to write it on the screen with a finger.</p>%s</section>
<section class="card"><h2>How to use them</h2><ul><li>One row a day is enough for a small child.</li><li>First trace with a finger, then with a thick crayon, then a pencil.</li><li>Say the letter and its word together: అ – అమ్మ, ఆ – ఆవు.</li><li>If your family or school writes a letter another way, follow that.</li></ul></section></div>""" % (
        pdf("telugu-aksharalu-52", "అన్ని అక్షరాలు – all 52", 9), pdf("telugu-achulu", "అచ్చులు – vowels", 3), pdf("telugu-hallulu", "హల్లులు – consonants", 6),
        share("/telugu/worksheets/", "Telugu letters worksheets (PDF), free:"), letters("/telugu/tracing/achulu/", telugu.ACHULU, telugu.LETTERS), letters("/telugu/tracing/hallulu/", telugu.HALLULU, telugu.CONSONANTS))
    return page("/telugu/worksheets/", "parents", "Telugu alphabet tracing worksheets PDF – 52 aksharalu, free – HERO Palaka",
                "తెలుగు అక్షరమాల వర్క్‌షీట్లు: free Telugu varnamala tracing worksheets in PDF, all 52 letters, achulu and hallulu. Print for home or school.", b, pic="telugu")


def trace_page(slug):
    order = [x[0][0] for x in SETS]
    k = order.index(slug)
    (sl, _tab, title, lead, items, lines), base = SETS[k]
    nxt = SETS[k + 1] if k + 1 < len(SETS) else None
    data = {"key": sl, "title": title, "items": [{a: v for a, v in it.items() if a in ("n", "s", "c", "svg", "say", "lines", "w")} for it in items], "lines": [list(x) for x in lines]}
    if sl in ("achulu", "hallulu"):
        data["lang"] = "te"
    b = """<h1 class="sr">{title}</h1><section class="play">
<div class="stage"><canvas id="slate" aria-label="Trace with your finger"></canvas><div id="burst" aria-hidden="true"></div><button type="button" class="bignext" id="next2" aria-label="Next" hidden>{i_next}</button>
<div class="sh" id="pick" hidden><div class="tabs">{tabs}</div><div class="tabs looks">{looks}</div><div class="ltr"></div></div><div class="sh" id="inks" hidden><div class="crayons"></div></div></div>
<div class="bar"><button type="button" class="ico ink" id="ink" aria-label="Colour" aria-expanded="false"><i></i></button><button type="button" class="ico" id="prev" aria-label="Back">{i_prev}</button>
<button type="button" class="cur" id="open" aria-label="Choose" aria-expanded="false"><b id="now"></b>{i_up}</button><button type="button" class="ico" id="next" aria-label="Next">{i_next}</button><button type="button" class="ico" id="again" aria-label="Again">{i_again}</button></div></section>
<p id="hint" class="sr" role="status"></p>
<dialog id="lvdone" aria-label="All done"><div class="cup"><span class="svbig"></span>🏆</div><p class="stars" id="cstars"></p><div class="dr"><button type="button" class="ico" data-close aria-label="Stay here">{i_again}</button><a class="ico go" href="{nxt}" autofocus aria-label="Next">{i_next}</a></div></dialog>
<script>window.TRACE={data};</script><script src="{js}" defer></script>""".format(
        looks="".join('<button type="button" class="ico" data-look="%s" aria-label="%s">%s</button>' % x for x in (
            ("road", "Road", '<svg viewBox="0 0 40 40"><path d="M8 32Q20 4 32 32" fill="none" stroke="#A8D5F2" stroke-width="9" stroke-linecap="round"/></svg>'),
            ("dots", "Dots", '<svg viewBox="0 0 40 40"><g fill="#2A78AB">%s</g></svg>' % "".join('<circle cx="%.1f" cy="%.1f" r="2.2"/>' % (8 + 24 * t, 32 - 56 * t * (1 - t)) for t in (0, .14, .28, .42, .58, .72, .86, 1))),
            ("write", "Write", '<svg viewBox="0 0 40 40"><path d="M9 31l2-7 15-15 5 5-15 15z" fill="#F7861B" stroke="#3A2A26" stroke-width="2" stroke-linejoin="round"/></svg>'))),
        title=title, i_prev=IC["prev"], i_next=IC["next"], i_up=IC["up"], i_again=IC["again"], nxt=AFTER.get(sl) or nxt[1] + nxt[0][0] + "/", js=ver("trace.js"),
        tabs="".join('<a class="ico" href="%s%s/#pick" aria-label="%s"%s>%s</a>' % (bs, x[0], x[2], ' aria-current="page"' if x[0] == sl else "", icon(SETIC[x[0]])) for x, bs in SETS),
        data=json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    t, d = SEO[sl]
    return page(base + sl + "/", "kids", t + " – HERO Palaka", d, b, True, pic="telugu" if base.startswith("/telugu") else "home")


def count_page():
    b = """<h1 class="sr">Count with Hero</h1><section class="play"><div class="stage count"><div id="things"></div><div class="answers" id="answers"></div><div id="burst" aria-hidden="true"></div>
<div class="sh" id="pick" hidden><div class="tabs lvlpick">{lv}</div></div></div>
<div class="bar"><button type="button" class="cur" id="open" aria-label="How many" aria-expanded="false"><b id="now"></b>{up}</button><button type="button" class="ico" id="again" aria-label="New">{again}</button></div></section>
<p id="hint" class="sr" role="status"></p><script>window.HPTHINGS={things};</script><script src="{js}" defer></script>""".format(things=json.dumps(sorted({e for _g, _i, k, its in bank.GROUPS if k in ("animals", "birds", "sea", "bugs", "fruits", "veg", "flowers", "travel", "toys", "sky") for _n, e, _c in its if e and "\u200d" not in e}), ensure_ascii=False),
        up=IC["up"], again=IC["again"], js=ver("count.js"), lv="".join('<button type="button" class="ico" data-max="%d" aria-label="1 to %d"><b>%d</b></button>' % (n, n, n) for n in (5, 10, 20)))
    return page("/numbers/count/", "kids", "Count with Hero – counting game for kids 1 to 20 – HERO Palaka",
                "A calm counting game for young children: tap each thing to count, then pick the number. 1–5, 1–10, 1–20. Free, no login.", b, True)


COLOURS = [("Red", "#E53935", "🍎🍓🍅🌹"), ("Blue", "#1E7BE0", "💙🐳📘"), ("Green", "#36A64F", "🐸🥒🍃🥦"), ("Yellow", "#FFD21F", "🍌🍋🌻🐥"), ("Orange", "#F7861B", "🥕🍊🏀"), ("Pink", "#FF8FBF", "🌸🐷🎀"),
           ("Purple", "#8646C9", "🍇💜🍆"), ("Brown", "#8A5733", "🐻🍫🐴"), ("Black", "#26262B", "🖤🎱"), ("White", "#FFFFFF", "🥛🐑🥚")]


def game(path, title, page_title, desc, stage, bar, data, js, nxt, sheet=""):
    """one screen: the game, then its row"""
    b = """<h1 class="sr">%s</h1><section class="play"><div class="stage %s">%s<div id="burst" aria-hidden="true"></div><button type="button" class="bignext" id="next2" aria-label="Next" hidden>%s</button>%s</div><div class="bar">%s</div></section>
<p id="hint" class="sr" role="status"></p>%s<script>window.GAME=%s;</script><script src="%s" defer></script>""" % (
        title, js, stage, IC["next"], sheet, bar, DONE.format(i_again=IC["again"], i_next=IC["next"], nxt=nxt), json.dumps(data, ensure_ascii=False, separators=(",", ":")), ver(js + ".js"))
    return page(path, "kids", page_title + " – HERO Palaka", desc, b, True)


DONE = """<dialog id="lvdone" aria-label="All done"><div class="cup"><span class="svbig"></span>🏆</div><p class="stars" id="cstars"></p><div class="dr"><button type="button" class="ico" data-close aria-label="Stay here">{i_again}</button><a class="ico go" href="{nxt}" autofocus aria-label="Next">{i_next}</a></div></dialog>"""
ICB = '<button type="button" class="ico" id="%s" aria-label="%s">%s</button>'
CUR = '<button type="button" class="cur" id="open" aria-label="Choose" aria-expanded="false"><b id="now"></b>%s</button>'


PICS = pictures.all_pics()


def bank_sets():
    """every group of the bank with its pictures (an emoji, or our own drawing)"""
    return [{"n": n, "i": i, "k": k, "f": bank.FAMILY.get(k, k), "w": [dict({"n": w, "p": e or PICS[w]}, **({"c": c} if c else {})) for w, e, c in its]} for n, i, k, its in bank.GROUPS]


def find_page():
    modes = [("mix", "🎲"), ("flowers", "🌸"), ("animals", "🐘"), ("birds", "🦜"), ("sea", "🐳"), ("bugs", "🐞"), ("fruits", "🍎"), ("veg", "🥕"), ("space", "🪐"), ("travel", "🚌"),
             ("toys", "🧸"), ("shapes", "🔺"), ("num", "123"), ("cap", "ABC"), ("small", "abc"), ("te", "అ"), ("col", "🎨")]
    te = [x["n"] for x in telugu.ACHULU + telugu.HALLULU if len(x["n"]) == 1]
    data = {"key": "find", "groups": bank_sets(), "te": te, "modes": modes, "cols": {k: c for k, (_n, c, _t) in zip("rbgyopunkw", COLOURS)}}
    sh = ('<div class="sh" id="pick" hidden><div class="tabs big wrap">%s</div><div class="tabs lvls">%s</div></div>' % (
        "".join('<button type="button" class="ico" data-m="%s" aria-label="%s"><b class="n%d">%s</b></button>' % (k, k, len(i), i) for k, i in modes),
        "".join('<button type="button" class="ico" data-l="%d" aria-label="Level %d"><b>%s</b></button>' % (l, l, "⭐" * n) for n, l in ((1, 1), (2, 3), (3, 6)))))
    stage = '<button type="button" class="askq find" id="ask"></button><div id="field"></div>'
    bar = CUR % IC["up"] + '<span class="lv" aria-label="Level">⭐<b id="lv">1</b></span>' + ICB % ("again", "New", IC["again"])
    return game("/play/find/", "Find it", "Find it – a seek and find game for kids: pictures, numbers, letters", "Find every flower, animal, planet, number or letter hidden on the screen. "
                "New every time, slowly harder. ABC, 123 and Telugu letters too. Free, no login.", stage, bar, data, "find", "/english/words/", sh)


def name_page():
    """My name: a parent types the child's name once; the child writes it, letter by letter, with the ABC strokes (kept on this device only)"""
    h = trace_page("capital")
    h = h.replace("/english/tracing/capital/", "/english/my-name/").replace('"key":"capital"', '"key":"myname"')
    h = re.sub(r"<title>.*?</title>", "<title>Write my name – name tracing for kids – HERO Palaka</title>", h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', r"\1A parent types the child's name once, then the child traces it letter by letter. The name stays on this device only. Free, no login.", h)
    form = ('<form class="nm" id="nmf"><label>Child&#39;s name<input id="nm" maxlength="14" autocomplete="off" autocapitalize="characters" placeholder="SRAVANI"></label>'
            '<button class="ico go" aria-label="OK">%s</button></form>' % IC["next"])
    h = h.replace('<div class="tabs looks">', form + '<div class="tabs looks">', 1)
    pre = ("<script>(function(){var T=window.TRACE,n='';try{n=(localStorage.getItem('hp-name')||'').toUpperCase().replace(/[^A-Z]/g,'')}catch(e){}"
           "var by={};T.items.forEach(function(x){by[x.n]=x});if(n){T.items=n.split('').map(function(c){return by[c]});T.key='myname-'+n}"
           "document.addEventListener('DOMContentLoaded',function(){var f=document.getElementById('nmf'),i=document.getElementById('nm');i.value=n;"
           "f.onsubmit=function(e){e.preventDefault();try{localStorage.setItem('hp-name',i.value.toUpperCase().replace(/[^A-Z]/g,''))}catch(_){}location.reload()};"
           "if(!n)setTimeout(function(){window.HPSHEET&&window.HPSHEET('pick');i.focus()},400)})})();</script>")
    return h.replace('<script src="/assets/trace.js', pre + '<script src="/assets/trace.js', 1)


PLAYS = [  # path, game, title, page title, description, icon for the sheet
    ("/play/memory/", "memory", "Memory", "Memory game for kids – find the pairs", "Turn two cards and find the pairs: animals, fruits, flowers, planets and more. A new set every time. Free, no login."),
    ("/play/odd-one-out/", "odd", "Odd one out", "Odd one out – which one is different?", "Three of a kind and one that is not: find the different one. Hundreds of pictures, new every round. Free, no login."),
    ("/play/what-next/", "next", "What comes next", "What comes next – patterns for kids", "Look at the pattern and pick what comes next. Easy at first, slowly harder. Free, no login."),
    ("/play/shadows/", "shadow", "Shadows", "Shadow match for kids – whose shadow is it?", "Look at the shadow and find the picture that made it. Hundreds of pictures. Free, no login."),
    ("/play/spot/", "spot", "Spot it", "Spot the difference for kids", "Two pictures, a few things changed: find what is different. New every time. Free, no login."),
    ("/play/letter-grid/", "lgrid", "Letter grid", "Letter grid – find every letter: ABC, abc, 123, అ ఆ", "A grid of letters: find every A, every b, every 7 or every అ. Look-alike letters later. Free, no login."),
    ("/english/word-search/", "wsearch", "Word search", "Word search for kids – with pictures", "Short words with their pictures hidden in a grid: slide your finger across the word. For ages 5 and up. Free, no login."),
    ("/play/maze/", "maze", "Maze", "Maze for kids – help the bunny find the carrot", "Slide your finger to take the little one to its food. A new maze every time, bigger as you go. Free, no login."),
]


def play_page(path, kind, title, ptitle, desc):
    data = {"key": kind, "game": kind}
    if kind not in ("lgrid", "maze"):
        data["groups"] = bank_sets()
    if kind == "lgrid":
        data["te"] = [x["n"] for x in telugu.ACHULU + telugu.HALLULU if len(x["n"]) == 1]
        data["modes"] = [["cap", "ABC"], ["small", "abc"], ["num", "123"], ["te", "అ"]]
    modes = "".join('<button type="button" class="ico" data-m="%s" aria-label="%s"><b class="n%d">%s</b></button>' % (k, i, len(i), i) for k, i in data.get("modes", []))
    sh = '<div class="sh" id="pick" hidden>%s<div class="tabs lvls">%s</div></div>' % ('<div class="tabs big">%s</div>' % modes if modes else "",
        "".join('<button type="button" class="ico" data-l="%d" aria-label="Level %d"><b>%s</b></button>' % (l, l, "⭐" * l) for l in (1, 2, 3)))
    nxt = dict((k, p) for p, k, *_r in PLAYS)
    order = [k for _p, k, *_r in PLAYS]
    return game(path, title, ptitle, desc, '<button type="button" class="askq find" id="ask" hidden></button><div id="pb"></div>',
                CUR % IC["up"] + ICB % ("again", "New", IC["again"]), data, "play", nxt[order[(order.index(kind) + 1) % len(order)]], sh)


def words_page():
    data = {"key": "words", "ask": "Where is the ", "sets": bank_sets()}
    sh = '<div class="sh" id="pick" hidden><div class="tabs big wrap">%s</div></div>' % "".join('<button type="button" class="ico" data-i="%d" data-k="%s" aria-label="%s">%s</button>' % (i, x[2], x[0], x[1]) for i, x in enumerate(bank.GROUPS))
    return game("/english/words/", "Words", "First words for kids – animals, food, vehicles", "First words for young children: tap a picture to hear its name, then find it. Free, no login.", '<button type="button" class="askq" id="ask" hidden></button><div id="pics"></div>',
                CUR % IC["up"] + ICB % ("m-see", "Look", IC["eye"]) + ICB % ("m-find", "Find", IC["ask"]) + ICB % ("again", "Again", IC["again"]), data, "words", "/english/colours/", sh)


def colours_page():
    things = {k: [] for k in "rbgyopunkw"}
    for _g, _i, _k, its in bank.GROUPS:
        for w, e, c in its:
            if c and e and e not in things[c] and _k not in ("feelings",):
                things[c].append(e)
    data = {"key": "colours", "ask": "Find ", "sets": [{"n": "Colours", "i": "", "w": [{"n": n, "c": c, "t": list(dict.fromkeys(re.findall(".\ufe0f?", t) + things[k]))} for k, (n, c, t) in zip("rbgyopunkw", COLOURS)]}]}
    return game("/english/colours/", "Colours", "Colours for kids – names, find and sort", "Ten colours for young children: hear the name, find the colour, then put things in the right bucket. Free, no login.", '<button type="button" class="askq" id="ask" hidden></button><div id="pics"></div>',
                ICB % ("m-see", "Look", IC["eye"]) + ICB % ("m-find", "Find", IC["ask"]) + ICB % ("m-sort", "Sort", IC["bucket"]) + ICB % ("again", "Again", IC["again"]), data, "words", "/play/colouring/")


def picture_page(kind):
    paint = kind == "colouring"
    data = {"key": "paint" if paint else "puzzle", "pics": art.animals()}
    tabs = "" if paint else '<div class="tabs big" id="cuts">%s</div>' % "".join('<button type="button" class="ico" data-n="%d" aria-label="%d pieces"><b>%d</b></button>' % (n, n, n) for n in (4, 6, 9))
    sh = '<div class="sh" id="pick" hidden>%s<div class="thumbs"></div></div>' % tabs
    bar = ICB % ("prev", "Back", IC["prev"]) + CUR % IC["up"] + ICB % ("next", "Next", IC["next"]) + ICB % ("again", "Again", IC["again"])
    if paint:
        return game("/play/colouring/", "Colouring", "Colouring for kids – animals, flowers, space", "Colouring pages for young children: pick a colour, tap a part of the animal. 20 pictures drawn by us, and each one comes alive when it is finished. Free, no login.", '<div id="art"></div><div id="pal"></div>', bar, data, "colouring", "/play/puzzle/", sh)
    return game("/play/puzzle/", "Puzzle", "Animal puzzles for kids – 4, 6 and 9 pieces", "Simple jigsaw puzzles for young children: 20 pictures in 4, 6 or 9 big pieces. Free, no login.", '<div id="board"></div>', bar, data, "puzzle", "/play/colouring/", sh)


def parents():
    sets = [{"key": x[0], "items": [{a: it[a] for a in ("n", "s", "c", "svg", "lines") if a in it} for it in x[4]], "lines": [list(y) for y in x[5]]} for x, _b in SETS]
    b = """<div class="in txt"><h1>Parents</h1>
<section class="card"><h2>Worksheets</h2><p>Pick a letter to print it. A4, twelve times.</p><div class="tabs" id="wtabs">{tabs}</div><div class="ltr" id="wl"></div><a class="dl" href="/telugu/worksheets/"><b>తెలుగు – all 52 letters</b><span>PDF, 9 pages</span></a></section>
<section class="card"><h2>Tell a friend</h2><p>Send this site to a family with small children.</p>{share}</section>
<section class="card" id="myprog"><h2>Your child's stars</h2><div class="plist"></div><button type="button" class="pb" id="pclear">Clear the stars</button></section>
<section class="card"><h2>Good to know</h2><ul><li>No login, no sign-up, no payment.</li><li>No timers. A wrong answer only gets "let's count again".</li><li>Settings open after a small sum for parents. There you can also lock the YouTube button.</li><li>Stars are kept on this device only.</li></ul></section>
<section class="card"><h2>How we teach writing</h2>{how}<details><summary>Where this comes from</summary><ul>{src}</ul></details></section>
<section class="card"><h2>About us</h2><p>HERO Palaka began at home: a family making things for their own little one to learn with joy. Sravani is a curious little girl, and Hero is her talking slate.</p></section>
<p class="ft"><a href="/privacy/">Privacy</a></p></div><div id="sheet" aria-hidden="true"></div>
<script>window.SETS={data};</script><script src="{js}" defer></script>""".format(
        share=share("/", "Free Telugu, ABC and number games for kids:"), tabs="".join('<button type="button" class="ico" data-i="%d" aria-label="%s">%s</button>' % (i, x[2], icon(SETIC[x[0]])) for i, (x, _b) in enumerate(SETS)),
        how="".join("<details><summary>%s</summary><p>%s</p></details>" % (x[2], GROWN[x[0]]) for x, _b in SETS),
        src="".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (u, t) for t, u in SOURCES), data=json.dumps(sets, ensure_ascii=False, separators=(",", ":")), js=ver("print.js"))
    return page("/parents/", "parents", "For parents – HERO Palaka", "Printable tracing worksheets, your child's stars, and how HERO Palaka teaches writing.", b)


def search():
    b = """<div class="in"><h1 class="sr">Search</h1><input id="q" type="search" placeholder="ABC" autocomplete="off" aria-label="Search"><div class="g" id="res">%s</div></div>
<script>(function(){var q=document.getElementById('q'),a=[].slice.call(document.querySelectorAll('#res .it'));q.oninput=function(){var v=q.value.trim().toLowerCase();a.forEach(function(x){x.hidden=!!v&&x.dataset.w.indexOf(v)<0})}})();</script>""" % "".join(
        circle(x).replace('class="it', 'style="--k:%s" data-w="%s" class="it' % (c, html.escape((x[1] + " " + t + " " + x[5]).lower())), 1) for soon in (0, 1) for t, c, _d, its in SECTIONS for x in its if bool(x[2]) != bool(soon))
    return page("/search/", "find", "Search – HERO Palaka", "Search HERO Palaka games.", b)


def privacy():
    b = """<div class="in txt"><h1>Privacy</h1><section class="card"><p>There is no login, no sign-up and no account on this website; we do not ask your child for any personal information.</p>
<p>The games run in your browser on your device.</p><p>The YouTube button opens our channel on YouTube; YouTube's own policies apply there. Parents can lock the button in the settings.</p>
<p>If anything here changes, this page will say so.</p></section></div>"""
    return page("/privacy/", "parents", "Privacy – HERO Palaka", "HERO Palaka privacy.", b)


def moved(to):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>HERO Palaka</title><link rel="canonical" href="%s%s"><meta http-equiv="refresh" content="0;url=%s"></head><body><a href="%s">HERO Palaka</a></body></html>\n' % (BASE, to, to, to)


def main():
    pages = {"/": home(), "/parents/": parents(), "/search/": search(), "/privacy/": privacy(), "/telugu/worksheets/": telugu_sheets(), "/numbers/count/": count_page(),
             "/english/words/": words_page(), "/english/colours/": colours_page(), "/play/colouring/": picture_page("colouring"), "/play/find/": find_page(), "/english/my-name/": name_page(),
             **{p: play_page(p, k, t, pt, d) for p, k, t, pt, d in PLAYS}, "/play/puzzle/": picture_page("puzzle")}
    pages.update({bs + x[0] + "/": trace_page(x[0]) for x, bs in SETS})
    old = {"/english/": "/", "/numbers/": "/", "/stories/": "/", "/telugu/": "/", "/schools/": "/", "/about/": "/parents/"}      # pages that went away lead to the new place
    for path, text in list(pages.items()) + [(p, moved(t)) for p, t in old.items()]:
        d = os.path.join(HERE, *[p for p in path.split("/") if p])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(text)
    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % "".join("<url><loc>%s%s</loc></url>\n" % (BASE, u) for u in pages))
    with open(os.path.join(HERE, "robots.txt"), "w") as fh:
        fh.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
    open(os.path.join(HERE, ".nojekyll"), "w").close()
    print("✅ %d pages" % len(pages))


if __name__ == "__main__":
    main()
