"""build.py — writes the HERO పలక website (www.heropalaka.com) into this folder: English only.

    python3 build.py

Change the links in LINKS below (YouTube channel, playlists); everything else follows. No ads, no tracking, no cookies:
a site for children.
"""
import html
import json
import shutil
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://www.heropalaka.com"

# your links – put the real ones here (empty = the YouTube channel search)
LINKS = {
    "channel": "",
    "cartoon": "", "krishna": "", "badi": "", "rhymes": "", "katha": "",
}


def T(lang, te, en):
    return te if lang == "te" else en


def yt(key):
    return LINKS.get(key) or LINKS["channel"] or "https://www.youtube.com/results?search_query=HERO+Palaka+Telugu"


SERIES = [  # key, icon, colour, te name, en name, te about, en about
    ("cartoon", "🎨", "c1", "శ్రావణి & హీరో Cartoon Show", "Sravani & Hero Cartoon Show", "శ్రావణి, మాట్లాడే పలక హీరో – ప్రతి ఎపిసోడ్‌లో ఒక కొత్త విషయం", "Sravani and Hero, the talking slate – something new every episode"),
    ("krishna", "🪈", "c2", "కృష్ణ లీలలు", "Krishna Leelalu", "చిన్ని కృష్ణుడి కథలు – పిల్లలకు అర్థమయ్యే తెలుగులో", "Little Krishna's stories in simple Telugu"),
    ("badi", "✏️", "c3", "పలక బడి", "Palaka Badi", "అక్షరాలు, రంగులు, బడి పాటలు – ఆడుతూ నేర్చుకుందాం", "Letters, colours and school songs – learn while playing"),
    ("rhymes", "🎵", "c4", "Rhymes", "Rhymes", "పిల్లలు పాడుకునే పాటలు", "Songs children love to sing"),
    ("katha", "📖", "c1", "హీరో కథలు", "Hero Stories", "నీతి కథలు, మంచి అలవాట్లు", "Moral stories and good habits"),
]

# the four doors on the home page – English first (owner, 15 Dec 2026); every activity will also get a classroom (big screen) mode and an A4 worksheet
TRACKS = [  # slug, icon, colour, title, line, [(icon, name, about)]
    ("english", "🔤", 1, "English", "ABC, phonics and first words", [
        ("📏", "Lines", "Standing, sleeping and slanting lines – the first step to writing", "/english/tracing/lines/"),
        ("〰️", "Curves & Circles", "Curves, circles, zigzags and waves", "/english/tracing/curves/"),
        ("🅰️", "Capital Letters", "Trace A to Z with a finger", "/english/tracing/capital/"),
        ("🔡", "Small Letters", "Trace a to z with a finger", "/english/tracing/small/"),
        ("🔠", "Big and Small Together", "A then a, B then b – both shapes of each letter", "/english/tracing/pairs/"),
        ("🔊", "Phonics", "Tap a letter: hear its sound – A says /a/ as in apple"),
        ("👀", "First Words", "the, is, and … with pictures"),
        ("🎨", "Colours", "Learn the names of colours")]),
    ("numbers", "🔢", 3, "Numbers", "Counting, numbers and shapes", [
        ("✏️", "Numbers 0–9", "Trace 0 to 9 with a finger", "/numbers/tracing/digits/"),
        ("🥭", "Count with Hero", "Tap to count mangoes, stars and more – 1 to 20", "/numbers/count/"),
        ("🔺", "Shapes", "Circle, square, triangle – find them all"),
        ("🌑", "Shadow Match", "Drag each picture to its shadow")]),
    ("stories", "🎵", 4, "Stories & Songs", "Rhymes, picture stories and a memory game", [
        ("🎶", "English Rhymes", "Sing along with the words on screen"),
        ("📚", "Picture Stories", "Short 5-page moral stories"),
        ("🃏", "Memory Game", "Calm, no timer"),
        ("🖍️", "Colouring", "Colour Sravani, Hero and little Krishna")]),
    ("telugu", "🪔", 2, "Learn Telugu", "Telugu letters with sounds in English – for kids everywhere", [
        ("✍️", "Telugu Letters", "Trace the Telugu vowels and consonants, with English sounds"),
        ("🔤", "Guninthalu", "Join a letter and a vowel sign to make new sounds"),
        ("👆", "Tap & Listen", "Tap a picture, hear it in Telugu and English"),
        ("🪷", "Padyalu & Slokalu", "Listen, read along and learn the meaning"),
        ("🎉", "Festival Kits", "Sankranti, Ugadi, Diwali – colouring, a story and a song")]),
]
WORKSHEETS = [  # icon, name, about, colour
    ("✍️", "ABC tracing sheets", "A–Z, capital and small letters", 1),
    ("🔢", "Number tracing sheets", "0–9 and counting to 20", 3),
    ("🖍️", "Colouring pages", "Sravani, Hero, animals and festivals", 4),
    ("🪔", "Telugu letter sheets", "Vowels and consonants, with English sounds", 2),
    ("⭐", "Star charts & certificates", "Print a reward when a sheet is done", 5),
]


# a little playroom under the header: balloons, ABC blocks, a ball, stars, a kite – moving gently (drawn here, no picture files)
def toys(seed=0, tall=False):
    h = 120 if tall else 90
    import random
    r = random.Random(seed)
    cols = ["#E86A7A", "#4FA3D9", "#F0A030", "#4CAF6A", "#8E6CD9"]
    out = []
    xs = [40, 120, 200, 285, 370, 455]
    for k, x in enumerate(xs):
        c = cols[(k + seed) % 5]
        kind = (k + seed) % 5
        y = r.randint(18, h - 50)
        d = "%.1fs" % (3 + r.random() * 2)
        if kind == 0:     # balloon
            out.append("<g class='fl' style='animation-duration:%s'><path d='M%d %d q-6 18 4 34' stroke='#9a8a6a' fill='none' stroke-width='1.5'/>"
                       "<ellipse cx='%d' cy='%d' rx='17' ry='21' fill='%s'/><ellipse cx='%d' cy='%d' rx='5' ry='7' fill='#fff' opacity='.45'/></g>" % (d, x, y + 21, x, y, c, x - 6, y - 7))
        elif kind == 1:   # ABC block
            out.append("<g class='bo' style='animation-duration:%s'><rect x='%d' y='%d' width='34' height='34' rx='7' fill='%s'/>"
                       "<text x='%d' y='%d' font-size='22' font-weight='800' fill='#fff' text-anchor='middle' font-family='system-ui'>%s</text></g>" % (d, x - 17, y - 10, c, x, y + 15, "ABCDE"[r.randint(0, 4)]))
        elif kind == 2:   # star
            out.append("<path class='tw' style='animation-duration:%s' transform='translate(%d %d)' d='M0-14 4-4 14-4 6 3 9 13 0 7-9 13-6 3-14-4-4-4Z' fill='%s'/>" % (d, x, y, "#FFC83D"))
        elif kind == 3:   # ball
            out.append("<g class='bo' style='animation-duration:%s'><circle cx='%d' cy='%d' r='16' fill='%s'/><path d='M%d %d a16 16 0 0 1 32 0' fill='#fff' opacity='.35'/>"
                       "<path d='M%d %d h32' stroke='#fff' stroke-width='3' opacity='.6'/></g>" % (d, x, y, c, x - 16, y, x - 16, y + 4))
        else:             # kite
            out.append("<g class='sw' style='animation-duration:%s'><path d='M%d %d l16 20 -16 20 -16-20Z' fill='%s'/><path d='M%d %d v40' stroke='#fff' stroke-width='1.5'/>"
                       "<path d='M%d %d q8 12 0 22 q-8 10 0 20' stroke='#9a8a6a' fill='none' stroke-width='1.5'/></g>" % (d, x, y - 20, c, x, y - 20, x, y + 20))
    css = ("@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}@keyframes bo{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}"
           "@keyframes tw{0%,100%{opacity:1}50%{opacity:.45}}@keyframes sw{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}"
           ".fl{animation:fl 4s ease-in-out infinite}.bo{animation:bo 3s ease-in-out infinite}.tw{animation:tw 2.5s ease-in-out infinite}"
           ".sw{animation:sw 4s ease-in-out infinite;transform-box:fill-box;transform-origin:top}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 510 %d'><style>%s</style>"
            "<path d='M0 %d q42 -12 85 0 t85 0 t85 0 t85 0 t85 0 t85 0 V%d H0Z' fill='#FFE79A' opacity='.6'/>%s</svg>") % (h, css, h - 16, h, "".join(out))


ICONS = {   # tiny drawings for the bottom bar
    "kids": "<svg viewBox='0 0 24 24'><circle cx='12' cy='12' r='10' fill='#FFD25E'/><circle cx='9' cy='11' r='1.4' fill='#22332D'/><circle cx='15' cy='11' r='1.4' fill='#22332D'/><path d='M8.5 15q3.5 3 7 0' stroke='#22332D' stroke-width='1.6' fill='none' stroke-linecap='round'/><path d='M5 8q7-7 14 0' stroke='#E86A7A' stroke-width='2.4' fill='none' stroke-linecap='round'/></svg>",
    "parents": "<svg viewBox='0 0 24 24'><circle cx='8' cy='7' r='3.2' fill='#4FA3D9'/><path d='M2.5 20q0-8 5.5-8t5.5 8Z' fill='#4FA3D9'/><circle cx='16.5' cy='9' r='2.6' fill='#E86A7A'/><path d='M12 20q0-6.5 4.5-6.5T21 20Z' fill='#E86A7A'/></svg>",
    "about": "<svg viewBox='0 0 24 24'><circle cx='12' cy='12' r='10' fill='#4CAF6A'/><circle cx='12' cy='7.5' r='1.6' fill='#fff'/><rect x='10.6' y='10.5' width='2.8' height='7.5' rx='1.4' fill='#fff'/></svg>",
    "search": "<svg viewBox='0 0 24 24'><circle cx='10' cy='10' r='6.5' fill='#E8F4FC' stroke='#8E6CD9' stroke-width='2.6'/><path d='M15 15l5.5 5.5' stroke='#8E6CD9' stroke-width='3' stroke-linecap='round'/></svg>",
    "more": "<svg viewBox='0 0 24 24'><circle cx='5' cy='12' r='2.6' fill='#F0A030'/><circle cx='12' cy='12' r='2.6' fill='#E86A7A'/><circle cx='19' cy='12' r='2.6' fill='#4FA3D9'/></svg>",
}


def banner(title, lead, seed, tall=False):
    return "<section class='hero'><div class='toys%s t%d' aria-hidden='true'></div><div class='in hero-t'><h1>%s</h1><p class='lead'>%s</p></div></section>" % (" tall" if tall else "", seed, title, lead)


def page(lang, path, tab, title, desc, body):
    tabs = [("home", "/", "kids", "Kids"), ("parents", "/parents/", "parents", "Parents"), ("about", "/about/", "about", "About"), ("search", "/search/", "search", "Search")]
    cells = ['<a href="%s"%s>%s<span>%s</span></a>' % (h, ' aria-current="page"' if k == tab else "", ICONS[ic], n) for k, h, ic, n in tabs]
    cells.append('<button class="tab" type="button" data-open="menu">%s<span>More</span></button>' % ICONS["more"])
    cells.append('<div class="friend"><span class="yaybub" aria-hidden="true">Yay! 🎉</span><div class="help" role="dialog" aria-label="Help"><b>Hi! I am Sravani 😊<br>Need any help?</b>'
                 '<a href="/">🎮 Show me the games</a><a href="/search/">🔍 Find a game</a><a href="/parents/">👪 For grown-ups</a></div>'
                 '<button class="me" type="button" aria-label="Sravani – need help?"><img src="/assets/img/sravani-wave.svg" alt="" width="76" height="119"></button></div>')
    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{base}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{base}/assets/img/logo-en.webp">
<meta name="theme-color" content="#FFDA6E"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css"></head>
<body{bodycls}><a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="in bar"><a class="brand" href="/"><img src="/assets/img/logo-en-96.webp" alt="" width="46" height="46"><span class="word" aria-label="HERO Palaka"><i>H</i><i>E</i><i>R</i><i>O</i> <i>P</i><i>a</i><i>l</i><i>a</i><i>k</i><i>a</i></span></a>
<a class="yt" href="{yt}" data-gate rel="noopener" aria-label="HERO Palaka on YouTube"><span class="play"></span><span class="who"><b>HERO Palaka</b><small>on YouTube</small></span></a><button type="button" class="cog" id="cog" aria-label="Settings for grown-ups" title="Settings for grown-ups">⚙️</button></div></header>
<main id="main">{body}<p class="ft in">© HERO Palaka · No login · No sign-ups · No subscriptions</p></main>
<nav class="dock" aria-label="Sections"><div class="in">{cells}</div></nav>
<dialog id="menu" class="menu"><h2>More</h2><a href="/">🎮 Learn & play</a><a href="/parents/">👪 For parents</a><a href="/schools/">🏫 For schools</a><a href="/about/">ℹ️ About us</a><a href="/privacy/">🔒 Privacy</a>
<a href="https://www.prakamyam.com/">🪔 Prakamyam (Telugu Panchangam)</a><div class="row2"><button class="pb ln" data-close>Close</button></div></dialog>
<dialog id="hpset"><h2>⚙️ Settings for grown-ups</h2>
<label class="opt"><input type="checkbox" data-k="ytFree"><span><b>Open YouTube without asking</b><small>Off: a grown-ups' sum comes first. Turn on only if your child may open YouTube alone.</small></span></label>
<label class="opt"><input type="checkbox" data-k="cheer"><span><b>Cheering</b><small>Sravani and Hero Palaka cheer when a letter is done</small></span></label>
<label class="opt"><input type="checkbox" data-k="demo"><span><b>Show the way first</b><small>A pen draws each new shape along the arrows before the child starts</small></span></label>
<label class="opt"><input type="checkbox" data-k="arrows"><span><b>Direction arrows</b><small>Little arrows along the dotted line</small></span></label>
<label class="opt"><input type="checkbox" data-k="voice"><span><b>Say the letter</b><small>"A. A for apple" and "Well done!"</small></span></label>
<label class="opt"><input type="checkbox" data-k="sound"><span><b>Sounds</b><small>A soft ding when a line is done</small></span></label>
<p class="lvl"><b>How exact should tracing be?</b><label><input type="radio" name="lvl" value="easy"> Easy (age 3–4, always shows the way)</label><label><input type="radio" name="lvl" value="normal"> Normal</label><label><input type="radio" name="lvl" value="hard"> Neat (age 6+)</label></p>
<p class="sm">Saved on this device only – no account.</p><div class="row2"><button class="pb" type="button" data-x>Done</button></div></dialog>
<dialog id="gate"><h2>🔒 Grown-ups only</h2><p>Please solve: <b id="gq"></b></p><input id="ga" inputmode="numeric" autocomplete="off" aria-label="Answer">
<div class="row2"><button class="pb ln" data-close>Cancel</button><button class="pb" id="gok">Open</button></div></dialog>
<script src="/assets/site.js"></script>
</body></html>
""".format(title=html.escape(title), desc=html.escape(desc), base=BASE, path=path, body=body, yt=yt("channel"), cells="".join(cells),
           bodycls=' class="app"' if 'class="trace' in body else "")


def cards(items, colour=None):
    out = []
    for n, it in enumerate(items):
        ic, name, about = it[:3]
        k = colour or (n % 5 + 1)
        if len(it) > 3:
            key = it[3].rstrip("/").split("/")[-1]
            cnt = {"lines": 8, "curves": 8, "capital": 26, "small": 26, "pairs": 52, "digits": 10, "count": 20}.get(key)
            out.append(('<a class="game k%d" href="%s"' + (' data-prog="%s/%d"' % (key, cnt) if cnt else "") + '><span class="chip new">Play</span><span class="ic">%s</span><b>%s</b><small>%s</small></a>') % (k, it[3], ic, name, about))
        else:
            out.append('<div class="game k%d"><span class="chip">Soon</span><span class="ic">%s</span><b>%s</b><small>%s</small></div>' % (k, ic, name, about))
    return '<div class="grid">' + "".join(out) + "</div>"


def doors():
    return '<div class="doors">' + "".join(
        '<a class="door k%d" href="/%s/" data-keys="%s"><span class="ic">%s</span><span><b>%s</b><small>%s</small></span><span class="dch"></span><span class="go">›</span></a>'
        % (c, slug, ",".join(it[3].rstrip("/").split("/")[-1] for it in items if len(it) > 3), ic, title, line) for slug, ic, c, title, line, items in TRACKS) + "</div>"


def sheets():
    return '<div class="grid">' + "".join(
        '<div class="game k%d"><span class="chip">Soon</span><span class="ic">%s</span><b>%s</b><small>%s · A4 PDF</small></div>' % (c, ic, n, a)
        for ic, n, a, c in WORKSHEETS) + "</div>"


def home(lang):
    b = (banner("What shall we learn today?", "Pick a door – English, numbers, stories and songs, or Telugu.", 0, True)
         + "<div class='in'><a id='carry' class='carry' hidden href='/'><span class='ic'>▶️</span><span><b></b><small></small></span></a>" + doors()
         + "<h2 class='sec'>🖨️ Printable worksheets</h2><p class='lead'>Free A4 sheets to practise away from the screen.</p>" + sheets() + "</div>")
    return page(lang, "/", "home", "HERO Palaka – learn English, numbers and Telugu, for kids",
                "Free learning games for young children: ABC tracing, phonics, numbers, rhymes, stories and Telugu letters. No login, no sign-ups.", b)


def track(slug):
    for sl, ic, c, title, line, items in TRACKS:
        if sl == slug:
            b = banner("%s %s" % (ic, title), line, (c + 1) % 5) + "<div class='in'>" + cards(items, c) + "</div>"
            return lambda lang: page(lang, "/%s/" % sl, "home", "%s – HERO Palaka" % title, "%s: %s. Free, no login." % (title, line), b)


# ───────── the tracing slate: 4 pages (owner, 15 Dec 2026) – strokes are SVG paths in a 100×100 box, in writing order ─────────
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


def trace_page(slug, PAGES=None, base="/english/tracing/"):
    PAGES = PAGES or TRACE_PAGES
    for sl, tab, title, lead, items, lines in PAGES:
        if sl != slug:
            continue
        tabs = "".join('<a href="%s%s/" data-lv="%s" data-n="%d"%s>%s</a>' % (base, x[0], x[0], len(x[4]), ' aria-current="page"' if x[0] == sl else "", x[1]) for x in PAGES)
        order = [x[0] for x in PAGES]
        nxt = order[order.index(sl) + 1] if order.index(sl) + 1 < len(order) else ""
        for it in items:
            it["tip"] = TIPS.get(it["n"], "")
            if it.get("kind") == "Capital":
                it["tip"] = TIPS.get(it["n"], "")
        grown = """<section class="in grown"><h2>For grown-ups: how we teach this</h2><p>%s</p>
<p class="now"><b id="tipn"></b> <span id="tipt"></span></p><details><summary>Where this comes from</summary><ul>%s</ul>
<p class="sm">We follow the movements these programmes teach and explain them in our own words.</p></details></section>""" % (
            GROWN[sl], "".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (u, t) for t, u in SOURCES))
        b = """<div class="in tr-top"><nav class="ttabs" aria-label="Tracing"><a class="home" href="/" aria-label="Home">🏠</a>{tabs}</nav><h1>✍️ {title}</h1><p class="lead">{lead}</p></div>
<section class="trace"><p id="tstat" class="tstat"></p><div class="pickrow"><button type="button" class="pa" id="pl" aria-label="Scroll left">‹</button><div class="pick" role="toolbar" aria-label="Choose"></div><button type="button" class="pa" id="pr" aria-label="Scroll right">›</button></div>
<div class="sl"><div class="face" aria-hidden="true"><svg viewBox="0 0 60 22"><g class="eyes"><ellipse cx="20" cy="9" rx="3.2" ry="4" fill="#fff"/><ellipse cx="40" cy="9" rx="3.2" ry="4" fill="#fff"/><circle cx="20.6" cy="9.6" r="1.7" fill="#1b2a24"/><circle cx="40.6" cy="9.6" r="1.7" fill="#1b2a24"/></g>
<g class="happy"><path d="M16 10 q4-6 8 0 M36 10 q4-6 8 0" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/></g>
<path class="m1" d="M24 16 q6 4 12 0" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/><path class="m2" d="M22 14 q8 9 16 0 z" fill="#fff"/></svg></div>
<p id="hint" class="chalk" role="status"></p>
<canvas id="slate" aria-label="Tracing slate – trace with your finger"></canvas><div id="burst" aria-hidden="true"></div>
<div id="done"><b>⭐ Well done!</b><button type="button" class="bignext" id="next2" aria-label="Next"><span>›</span><small id="nextlbl">Next</small></button></div></div>
<div class="prog"><span id="pbar"><i></i></span><b id="pcount"></b></div>
<div class="crayons" role="toolbar" aria-label="Crayon colour"></div>
<div class="tools2"><button type="button" id="show" title="Show me">👀<span> Show me</span></button><button type="button" id="again" title="Again">↺<span> Again</span></button>
<button type="button" id="full" title="Classroom">🖥️<span> Classroom</span></button>
<button type="button" id="print" title="Worksheet">🖨️<span> Worksheet</span></button></div>
<div hidden><button type="button" id="prev"></button><span id="tname"></span><button type="button" id="next"></button></div></section>
<div id="sheet" aria-hidden="true"></div>
{grown}
<dialog id="lvdone"><div class="cert"><p class="big">🏆</p><h2>Level complete!</h2><p>Every one done: <b>{title}</b></p><p class="stars" id="cstars"></p></div>
<div class="row2"><button class="pb ln" type="button" data-x>Stay here</button>{nextbtn}</div></dialog>
<script>window.TRACE={data};</script><script src="/assets/trace.js" defer></script>""".format(
            tabs=tabs, title=title, lead=lead, grown=grown,
            nextbtn=('<a class="pb" href="' + base + '%s/" style="display:flex;align-items:center;justify-content:center;text-decoration:none">Next level ›</a>' % nxt) if nxt else '<a class="pb" href="/" style="display:flex;align-items:center;justify-content:center;text-decoration:none">More games ›</a>',
            data=json.dumps({"key": sl, "level": order.index(sl) + 1, "items": items, "lines": [list(x) for x in lines]}, ensure_ascii=False))
        return lambda lang: page(lang, base + "%s/" % sl, "home", "%s tracing for kids – free – HERO Palaka" % title,
                                 "%s %s Free tracing for kids on phone, tablet or classroom screen, with a printable worksheet. No login." % (title + ":", lead), b)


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


def count_page(lang):
    b = """<div class="in tr-top"><nav class="ttabs" aria-label="Numbers"><a class="home" href="/" aria-label="Home">🏠</a><a href="/numbers/tracing/digits/">Numbers 0–9</a><a href="/numbers/count/" aria-current="page">Count</a></nav>
<h1>🥭 Count with Hero</h1><p class="lead">Tap each one to count it, then pick the number.</p></div>
<section class="trace count"><p id="tstat" class="tstat"></p><div class="lvlpick" role="toolbar" aria-label="How many"><button type="button" data-max="5">1–5</button><button type="button" data-max="10">1–10</button><button type="button" data-max="20">1–20</button></div>
<div class="sl paper cbox"><div id="things" aria-live="polite"></div><p id="hint" class="chalk"></p><div id="burst" aria-hidden="true"></div></div>
<div class="answers" id="answers" hidden></div><div class="prog"><span id="pbar"><i></i></span><b id="pcount"></b></div>
<div class="tools2"><button type="button" id="again" title="New round">↺<span> New round</span></button></div></section>
<section class="in grown"><h2>For grown-ups: how we teach this</h2><p>Children first touch each thing once while saying the number – one touch, one number. The last number said is how many there are.
Then they find that number. Start with 1–5; move to 1–10 and 1–20 when it feels easy. Count real things at home the same way.</p></section>
<script src="/assets/count.js" defer></script>"""
    return page(lang, "/numbers/count/", "home", "Count with Hero – counting game for kids 1 to 20 – HERO Palaka",
                "A calm counting game for young children: tap each thing to count, then pick the number. 1–5, 1–10, 1–20. Free, no login.", b)


def schools(lang):
    b = banner("For schools", "Free for classrooms – English, numbers and Telugu.", 2) + """<div class="in">
<section class="card"><h2>What we offer</h2><ul class="ok">
<li><b>Classroom mode</b> – every game on the projector or smart board: big letters, one tap to full screen, the whole class plays together</li>
<li><b>Worksheets</b> – A4 PDFs to print for the whole class: tracing, counting, colouring, Telugu letters</li>
<li><b>Works offline</b> – open it once, then it keeps working where the internet is weak</li>
<li><b>10-minute lesson cards</b> – watch this video, play this game, give this sheet</li>
<li><b>Assembly songs</b> – rhymes, padyalu and slokalu with printable words and a sing-along track</li>
<li><b>Festival kits</b> – Sankranti, Ugadi, Diwali: colouring, a short story and a song</li>
<li><b>No login, no sign-ups</b> – nothing for teachers or children to register</li></ul>
<p class="note">These are being built one by one – the first ones are English: ABC tracing with its classroom mode and worksheet.</p></section>
<section class="card"><h2>How a class could use it</h2><ul class="ok"><li>Show the letter or number on the big screen with classroom mode</li>
<li>Children trace it in the air, then on the printed sheet</li><li>Finish with a rhyme or a short story video</li></ul></section>
<h2 class="sec">🖨️ Worksheets</h2>""" + sheets() + "</div>"
    return page(lang, "/schools/", "", "For schools – HERO Palaka", "Free classroom games and printable worksheets for English, numbers and Telugu. No login.", b)


def parents(lang):
    b = banner("For parents", "What HERO Palaka is, and how to use it well with your child.", 1) + """<div class="in">
<section class="card"><h2>Our promise</h2><ul class="ok"><li>No login, no sign-ups, no subscriptions – open and play</li>
<li>Calm games: no timers, no pressure; a wrong answer gets a gentle "try again"</li>
<li>A grown-ups-only question before anything that opens YouTube</li><li>Made for phones and tablets</li></ul></section>
<section class="card"><h2>A few tips</h2><ul class="ok"><li>With young children, sit and play together – learning together sticks</li>
<li>Short sessions with breaks work best; outdoor play matters too</li><li>Print a worksheet – practice without a screen</li></ul></section>
<section class="card" id="myprog"><h2>⭐ Your child's progress</h2><p class="sm">Kept on this device only.</p><div class="plist"></div>
<button type="button" class="pb ln" id="pclear" style="padding:0 16px;margin-top:10px">Start again (clear stars)</button></section>
<h2 class="sec">🖨️ Worksheets</h2><p class="lead">Free A4 sheets to print at home.</p>""" + sheets() + "</div>"
    return page(lang, "/parents/", "parents", "For parents – HERO Palaka", "How HERO Palaka works and tips for using it with your child.", b)


def about(lang):
    b = banner("About us", "Who Sravani and Hero Palaka are.", 2) + """<div class="in">
<section class="card"><p>HERO Palaka began at home: a family making things for their own little one to learn with joy.</p>
<p>Sravani is a curious little girl. Hero is her magic talking slate – it writes letters, sings songs and tells stories.</p>
<p>We make every video and game ourselves – the drawings, the songs and the voices.</p></section></div>"""
    return page(lang, "/about/", "about", "About us – HERO Palaka", "Sravani and Hero Palaka – who we are.", b)


def search(lang):
    items = [{"ic": it[0], "t": it[1], "s": it[2] + " · " + title, "u": it[3] if len(it) > 3 else ""} for sl, _i, c, title, line, its in TRACKS for it in its]
    items += [{"ic": ic, "t": n, "s": a + " · Worksheet"} for ic, n, a, c in WORKSHEETS]
    b = banner("Search", "Find a game.", 3) + """<div class="in"><input id="q" type="search" placeholder="e.g. ABC, counting, Telugu, rhymes" autocomplete="off" aria-label="Search">
<div class="res grid" id="res"></div>
<script>const IT={items};function show(){{const q=document.getElementById('q').value.trim().toLowerCase();document.getElementById('res').innerHTML=IT.filter(x=>!q||(x.t+' '+x.s).toLowerCase().includes(q)).map((x,i)=>
'<'+(x.u?'a href="'+x.u+'"':'div')+' class="game k'+(i%5+1)+'"><span class="chip'+(x.u?' new">Play':'">Soon')+'</span><span class="ic">'+x.ic+'</span><b>'+x.t+'</b><small>'+x.s+'</small></'+(x.u?'a':'div')+'>').join('')||'<p class="lead">Nothing yet – try another word.</p>'}}
document.getElementById('q').oninput=show;show();</script></div>""".format(items=json.dumps(items, ensure_ascii=False))
    return page(lang, "/search/", "search", "Search – HERO Palaka", "Search HERO Palaka games.", b)


def privacy(lang):
    b = banner("Privacy", "Simple and honest.", 4) + """<div class="in"><section class="card"><p>There is no login, no sign-up and no account on this website; we do not ask your child for any personal information.</p>
<p>The games run in your browser on your device.</p><p>Links to YouTube are behind a grown-ups-only question; YouTube's own policies apply there.</p>
<p>If anything here changes, this page will say so.</p></section></div>"""
    return page(lang, "/privacy/", "", "Privacy – HERO Palaka", "HERO Palaka privacy.", b)


def main():
    pages = {"/": home, "/parents/": parents, "/about/": about, "/search/": search, "/privacy/": privacy, "/schools/": schools}
    pages.update({"/%s/" % t[0]: track(t[0]) for t in TRACKS})
    pages.update({"/english/tracing/%s/" % t[0]: trace_page(t[0]) for t in TRACE_PAGES})
    pages.update({"/numbers/tracing/%s/" % t[0]: trace_page(t[0], NUMBER_PAGES, "/numbers/tracing/") for t in NUMBER_PAGES})
    pages["/numbers/count/"] = count_page
    for old in ("videos", "games", "en", "kids"):
        shutil.rmtree(os.path.join(HERE, old), ignore_errors=True)
    for n in range(5):                                 # the playroom strips (repeat across any screen width)
        with open(os.path.join(HERE, "assets", "img", "toys-%d.svg" % n), "w") as fh:
            fh.write(toys(n, n == 0))
    urls = []
    for lang in ("en",):
        for path, fn in pages.items():
            d = os.path.join(HERE, *[p for p in path.split("/") if p])
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
                fh.write(fn(lang))
            urls.append(BASE + path)
    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n'
                 % "".join("<url><loc>%s</loc></url>\n" % u for u in urls))
    with open(os.path.join(HERE, "robots.txt"), "w") as fh:
        fh.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
    open(os.path.join(HERE, ".nojekyll"), "w").close()
    print("✅ %d pages" % len(urls))


if __name__ == "__main__":
    main()
