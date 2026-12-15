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

GAMES = [  # icon, te, en, te about, en about
    ("✍️", "పలక మీద దిద్దుదాం", "Tracing Slate", "అ, ఆ, A, B … వేలితో దిద్దండి", "Trace letters and numbers with a finger"),
    ("👆", "తాకి వినండి", "Tap & Listen", "బొమ్మను తాకితే తెలుగు, English పేరు", "Tap a picture, hear it in Telugu and English"),
    ("🔤", "గుణింతాల పలక", "Guninthalu Builder", "క + ా = కా", "Join a letter and a vowel sign – new sounds!"),
    ("🌑", "నీడను కనుక్కోండి", "Shadow Match", "బొమ్మను దాని నీడ దగ్గరికి లాగండి", "Drag each picture to its shadow"),
    ("🥭", "హీరో పలకతో లెక్కలు", "Count with Hero", "మామిడి పండ్లు, నక్షత్రాలు లెక్కపెడదాం", "Count mangoes and stars"),
    ("🖍️", "రంగులు వేద్దాం", "Colouring", "శ్రావణి, హీరో, చిన్ని కృష్ణుడికి రంగులు", "Colour Sravani, Hero and little Krishna"),
    ("📚", "బొమ్మల కథలు", "Picture Stories", "5 పేజీల చిన్న నీతి కథలు", "Short 5-page moral stories"),
    ("🪔", "పద్యాలు, శ్లోకాలు", "Padyalu & Slokalu", "విని, అర్థం తెలుసుకుందాం", "Listen and learn the meaning"),
    ("🃏", "జ్ఞాపక శక్తి ఆట", "Memory Game", "నెమ్మదిగా, తొందర లేకుండా", "Calm, no timer"),
    ("🖨️", "Print చేసుకునే పేజీలు", "Printables", "దిద్దే, రంగులు వేసే A4 పేజీలు", "A4 tracing and colouring sheets"),
]


def page(lang, path, tab, title, desc, body):
    dock = [("parents", "/parents/", "👪", "Parents"), ("about", "/about/", "ℹ️", "About"), None, ("search", "/search/", "🔍", "Search")]
    cells = []
    for d in dock:
        if d is None:
            cells.append('<div class="friend"><div class="help" role="dialog" aria-label="Help"><b>Hi! Need any help? 😊</b>'
                         '<a href="/">🎮 Show me the games</a><a href="/parents/">👪 For grown-ups</a></div>'
                         '<button class="me" type="button" aria-label="Sravani – need help?"><img src="/assets/img/sravani-wave.svg" alt="" width="76" height="119"></button></div>')
        else:
            k, h, ic, n = d
            cells.append('<a href="%s"%s><span class="i">%s</span>%s</a>' % (h, ' aria-current="page"' if k == tab else "", ic, n))
    cells.append('<button class="tab" type="button" data-open="menu"><span class="i">☰</span>More</button>')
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
<main id="main" class="in">{body}<p class="ft">© HERO Palaka · No login · No sign-ups · No subscriptions</p></main>
<nav class="dock" aria-label="Sections"><div class="in">{cells}</div></nav>
<dialog id="menu" class="menu"><h2>More</h2><a href="/">🎮 Games</a><a href="/parents/">👪 For parents</a><a href="/about/">ℹ️ About us</a><a href="/privacy/">🔒 Privacy</a>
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


def games_grid():
    return '<div class="grid">' + "".join(
        '<div class="game k%d"><span class="chip">Soon</span><span class="ic">%s</span><b>%s</b><small>%s</small></div>'
        % (i % 5 + 1, ic, ne, ae) for i, (ic, nt, ne, at, ae) in enumerate(GAMES)) + "</div>"


def home(lang):
    b = "<h1>What shall we play today?</h1><p class='lead'>Learning games for little ones – letters, numbers, colours, stories and songs.</p>" + games_grid()
    return page(lang, "/", "home", "HERO Palaka – learning games for kids", "Free learning games for young children: tracing letters, counting, colours, stories and songs. No login, no sign-ups.", b)


def parents(lang):
    b = """<h1>For parents</h1><p class="lead">What HERO Palaka is, and how to use it well with your child.</p>
<section class="card"><h2>Our promise</h2><ul class="ok"><li>No login, no sign-ups, no subscriptions – open and play</li>
<li>Calm games: no timers, no pressure; a wrong answer gets a gentle "try again"</li>
<li>A grown-ups-only question before anything that opens YouTube</li><li>Made for phones and tablets</li></ul></section>
<section class="card"><h2>A few tips</h2><ul class="ok"><li>With young children, sit and play together – learning together sticks</li>
<li>Short sessions with breaks work best; outdoor play matters too</li><li>Printable tracing and colouring sheets are coming – practice without a screen</li></ul></section>"""
    return page(lang, "/parents/", "parents", "For parents – HERO Palaka", "How HERO Palaka works and tips for using it with your child.", b)


def about(lang):
    b = """<h1>About us</h1><p class="lead">Who Sravani and Hero Palaka are.</p>
<section class="card"><p>HERO Palaka began at home: a family making things for their own little one to learn with joy.</p>
<p>Sravani is a curious little girl. Hero is her magic talking slate – it writes letters, sings songs and tells stories.</p>
<p>We make every video and game ourselves – the drawings, the songs and the voices.</p></section>"""
    return page(lang, "/about/", "about", "About us – HERO Palaka", "Sravani and Hero Palaka – who we are.", b)


def search(lang):
    items = [{"ic": ic, "t": ne, "s": ae} for ic, nt, ne, at, ae in GAMES]
    b = """<h1>Search</h1><p class="lead">Find a game.</p><input id="q" type="search" placeholder="e.g. letters, counting, colours" autocomplete="off" aria-label="Search">
<div class="res grid" id="res"></div>
<script>const IT={items};function show(){{const q=document.getElementById('q').value.trim().toLowerCase();document.getElementById('res').innerHTML=IT.filter(x=>!q||(x.t+' '+x.s).toLowerCase().includes(q)).map((x,i)=>
'<div class="game k'+(i%5+1)+'"><span class="chip">Soon</span><span class="ic">'+x.ic+'</span><b>'+x.t+'</b><small>'+x.s+'</small></div>').join('')||'<p class="lead">Nothing yet – try another word.</p>'}}
document.getElementById('q').oninput=show;show();</script>""".format(items=json.dumps(items, ensure_ascii=False))
    return page(lang, "/search/", "search", "Search – HERO Palaka", "Search HERO Palaka games.", b)


def privacy(lang):
    b = """<h1>Privacy</h1><section class="card"><p>There is no login, no sign-up and no account on this website; we do not ask your child for any personal information.</p>
<p>The games run in your browser on your device.</p><p>Links to YouTube are behind a grown-ups-only question; YouTube's own policies apply there.</p>
<p>If anything here changes, this page will say so.</p></section>"""
    return page(lang, "/privacy/", "", "Privacy – HERO Palaka", "HERO Palaka privacy.", b)


def main():
    pages = {"/": home, "/parents/": parents, "/about/": about, "/search/": search, "/privacy/": privacy}
    for old in ("videos", "games", "en", "kids"):
        shutil.rmtree(os.path.join(HERE, old), ignore_errors=True)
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
