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
        ("✍️", "ABC Tracing", "Trace A–Z, big and small, with a finger"),
        ("🔊", "Phonics", "Tap a letter: hear its sound – A says /a/ as in apple"),
        ("👀", "First Words", "the, is, and … with pictures"),
        ("🎨", "Colours", "Learn the names of colours")]),
    ("numbers", "🔢", 3, "Numbers", "Counting, numbers and shapes", [
        ("🥭", "Count with Hero", "Count mangoes and stars, 1 to 20"),
        ("✏️", "Number Tracing", "Trace 0–9 with a finger"),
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
    cells.append('<div class="friend"><div class="help" role="dialog" aria-label="Help"><b>Hi! I am Sravani 😊<br>Need any help?</b>'
                 '<a href="/">🎮 Show me the games</a><a href="/search/">🔍 Find a game</a><a href="/parents/">👪 For grown-ups</a></div>'
                 '<button class="me" type="button" aria-label="Sravani – need help?"><img src="/assets/img/sravani-wave.svg" alt="" width="76" height="119"></button></div>')
    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{base}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{base}/assets/img/logo-en.webp">
<meta name="theme-color" content="#FFDA6E"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css"></head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="in bar"><a class="brand" href="/"><img src="/assets/img/logo-en-96.webp" alt="" width="46" height="46">HERO Palaka</a>
<a class="yt" href="{yt}" data-gate rel="noopener" aria-label="HERO Palaka on YouTube – subscribe"><span class="play"></span><span class="who"><b>HERO Palaka</b><small>on YouTube</small></span><span class="sub">Subscribe</span></a></div></header>
<main id="main">{body}<p class="ft in">© HERO Palaka · No login · No sign-ups · No subscriptions</p></main>
<nav class="dock" aria-label="Sections"><div class="in">{cells}</div></nav>
<dialog id="menu" class="menu"><h2>More</h2><a href="/">🎮 Learn & play</a><a href="/parents/">👪 For parents</a><a href="/schools/">🏫 For schools</a><a href="/about/">ℹ️ About us</a><a href="/privacy/">🔒 Privacy</a>
<a href="https://www.prakamyam.com/">🪔 Prakamyam (Telugu Panchangam)</a><div class="row2"><button class="pb ln" data-close>Close</button></div></dialog>
<dialog id="gate"><h2>🔒 Grown-ups only</h2><p>To open YouTube, please solve: <b id="gq"></b></p><input id="ga" inputmode="numeric" autocomplete="off" aria-label="Answer">
<div class="row2"><button class="pb ln" data-close>Cancel</button><button class="pb" id="gok">Open</button></div></dialog>
<script>
const $=s=>document.querySelector(s);
document.querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>$('#'+b.dataset.open).showModal());
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
const fr=$('.friend');$('.friend .me').onclick=e=>{{e.stopPropagation();fr.classList.toggle('on')}};document.addEventListener('click',e=>{{if(!fr.contains(e.target))fr.classList.remove('on')}});
let go='';document.addEventListener('click',e=>{{const a=e.target.closest('a[data-gate]');if(!a)return;e.preventDefault();
const x=3+Math.floor(Math.random()*7),y=4+Math.floor(Math.random()*6);go=a.href;$('#gq').textContent=x+' + '+y+' = ?';$('#gq').dataset.v=x+y;$('#ga').value='';$('#ga').placeholder='';$('#gate').showModal();$('#ga').focus()}});
const ok=()=>{{if(+$('#ga').value===+$('#gq').dataset.v){{$('#gate').close();window.open(go,'_blank','noopener')}}else{{$('#ga').value='';$('#ga').placeholder='Try again'}}}};
$('#gok').onclick=ok;$('#ga').onkeydown=e=>{{if(e.key==='Enter')ok()}};
</script>
</body></html>
""".format(title=html.escape(title), desc=html.escape(desc), base=BASE, path=path, body=body, yt=yt("channel"), cells="".join(cells))


def cards(items, colour=None):
    return '<div class="grid">' + "".join(
        '<div class="game k%d"><span class="chip">Soon</span><span class="ic">%s</span><b>%s</b><small>%s</small></div>'
        % (colour or (n % 5 + 1), ic, name, about) for n, (ic, name, about) in enumerate(items)) + "</div>"


def doors():
    return '<div class="doors">' + "".join(
        '<a class="door k%d" href="/%s/"><span class="ic">%s</span><span><b>%s</b><small>%s</small></span><span class="go">›</span></a>'
        % (c, slug, ic, title, line) for slug, ic, c, title, line, items in TRACKS) + "</div>"


def sheets():
    return '<div class="grid">' + "".join(
        '<div class="game k%d"><span class="chip">Soon</span><span class="ic">%s</span><b>%s</b><small>%s · A4 PDF</small></div>' % (c, ic, n, a)
        for ic, n, a, c in WORKSHEETS) + "</div>"


def home(lang):
    b = (banner("What shall we learn today?", "Pick a door – English, numbers, stories and songs, or Telugu.", 0, True)
         + "<div class='in'>" + doors()
         + "<h2 class='sec'>🖨️ Printable worksheets</h2><p class='lead'>Free A4 sheets to practise away from the screen.</p>" + sheets() + "</div>")
    return page(lang, "/", "home", "HERO Palaka – learn English, numbers and Telugu, for kids",
                "Free learning games for young children: ABC tracing, phonics, numbers, rhymes, stories and Telugu letters. No login, no sign-ups.", b)


def track(slug):
    for sl, ic, c, title, line, items in TRACKS:
        if sl == slug:
            b = banner("%s %s" % (ic, title), line, (c + 1) % 5) + "<div class='in'>" + cards(items, c) + "</div>"
            return lambda lang: page(lang, "/%s/" % sl, "home", "%s – HERO Palaka" % title, "%s: %s. Free, no login." % (title, line), b)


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
<h2 class="sec">🖨️ Worksheets</h2><p class="lead">Free A4 sheets to print at home.</p>""" + sheets() + "</div>"
    return page(lang, "/parents/", "parents", "For parents – HERO Palaka", "How HERO Palaka works and tips for using it with your child.", b)


def about(lang):
    b = banner("About us", "Who Sravani and Hero Palaka are.", 2) + """<div class="in">
<section class="card"><p>HERO Palaka began at home: a family making things for their own little one to learn with joy.</p>
<p>Sravani is a curious little girl. Hero is her magic talking slate – it writes letters, sings songs and tells stories.</p>
<p>We make every video and game ourselves – the drawings, the songs and the voices.</p></section></div>"""
    return page(lang, "/about/", "about", "About us – HERO Palaka", "Sravani and Hero Palaka – who we are.", b)


def search(lang):
    items = [{"ic": ic, "t": n, "s": a + " · " + title} for sl, _i, c, title, line, its in TRACKS for ic, n, a in its]
    items += [{"ic": ic, "t": n, "s": a + " · Worksheet"} for ic, n, a, c in WORKSHEETS]
    b = banner("Search", "Find a game.", 3) + """<div class="in"><input id="q" type="search" placeholder="e.g. ABC, counting, Telugu, rhymes" autocomplete="off" aria-label="Search">
<div class="res grid" id="res"></div>
<script>const IT={items};function show(){{const q=document.getElementById('q').value.trim().toLowerCase();document.getElementById('res').innerHTML=IT.filter(x=>!q||(x.t+' '+x.s).toLowerCase().includes(q)).map((x,i)=>
'<div class="game k'+(i%5+1)+'"><span class="chip">Soon</span><span class="ic">'+x.ic+'</span><b>'+x.t+'</b><small>'+x.s+'</small></div>').join('')||'<p class="lead">Nothing yet – try another word.</p>'}}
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
