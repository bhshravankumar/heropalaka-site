"""build.py — writes the HERO పలక website (www.heropalaka.com) into this folder: Telugu at /, English at /en/.

    python3 build.py

Change the links in LINKS below (YouTube channel, playlists); everything else follows. No ads, no tracking, no cookies:
a site for children.
"""
import html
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
    ("✍️", "పలక మీద దిద్దుదాం", "Tracing Slate", "అ, ఆ, A, B … వేలితో దిద్దండి", "Trace అ, ఆ, A, B … with a finger"),
    ("👆", "తాకి వినండి", "Tap & Listen", "బొమ్మను తాకితే తెలుగు, English పేరు", "Tap a picture, hear it in Telugu and English"),
    ("🔤", "గుణింతాల పలక", "Guninthalu Builder", "క + ా = కా", "క + ా = కా, C + AT = CAT"),
    ("🌑", "నీడను కనుక్కోండి", "Shadow Match", "బొమ్మను దాని నీడ దగ్గరికి లాగండి", "Drag each picture to its shadow"),
    ("🥭", "హీరో పలకతో లెక్కలు", "Count with Hero", "మామిడి పండ్లు, నక్షత్రాలు లెక్కపెడదాం", "Count mangoes and stars"),
    ("🖍️", "రంగులు వేద్దాం", "Colouring", "శ్రావణి, హీరో, చిన్ని కృష్ణుడికి రంగులు", "Colour Sravani, Hero and little Krishna"),
    ("📚", "బొమ్మల కథలు", "Picture Stories", "5 పేజీల చిన్న నీతి కథలు", "Short 5-page moral stories"),
    ("🪔", "పద్యాలు, శ్లోకాలు", "Padyalu & Slokalu", "విని, అర్థం తెలుసుకుందాం", "Listen and learn the meaning"),
    ("🃏", "జ్ఞాపక శక్తి ఆట", "Memory Game", "నెమ్మదిగా, తొందర లేకుండా", "Calm, no timer"),
    ("🖨️", "Print చేసుకునే పేజీలు", "Printables", "దిద్దే, రంగులు వేసే A4 పేజీలు", "A4 tracing and colouring sheets"),
]


def page(lang, path, tab, title, desc, body):
    te = lang == "te"
    pre = "" if te else "/en"
    other = ("/en" + path) if te else (path or "/")
    tabs = [("home", "/", "🏠 " + T(lang, "హోమ్", "Home")), ("videos", "/videos/", T(lang, "వీడియోలు", "Videos")),
            ("games", "/games/", T(lang, "ఆటలు", "Games")), ("parents", "/parents/", T(lang, "తల్లిదండ్రులకు", "Parents"))]
    nav = "".join('<a href="%s%s"%s>%s</a>' % (pre, h, ' aria-current="page"' if k == tab else "", n) for k, h, n in tabs)
    return """<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{base}{pre}{path}"><link rel="alternate" hreflang="te" href="{base}{path}"><link rel="alternate" hreflang="en" href="{base}/en{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{base}/assets/img/logo-{lang}.webp">
<meta name="theme-color" content="#22332D"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css"></head>
<body><a class="skip" href="#main">{skip}</a>
<header class="hd"><div class="in bar"><a class="brand" href="{pre}/"><img src="/assets/img/logo-{lang}-96.webp" alt="" width="40" height="40">{site}</a>
<a class="lang" href="{other}" hreflang="{olang}" lang="{olang}">{oname}</a></div>
<nav class="in tabs" aria-label="{sec}">{nav}</nav></header>
<main id="main" class="in">{body}</main>
<footer class="ft"><div class="in"><p>© HERO పలక · {foot}</p><p><a href="{pre}/parents/">{par}</a> · <a href="{pre}/privacy/">{priv}</a> · <a href="https://www.prakamyam.com/">ప్రాకామ్యం</a></p></div></footer>
</body></html>
""".format(lang=lang, title=html.escape(title), desc=html.escape(desc), base=BASE, pre=pre, path=path, body=body, skip=T(lang, "ముఖ్య భాగానికి", "Skip to content"),
           site=T(lang, "హీరో పలక", "HERO Palaka"), other=other, olang="en" if te else "te", oname="English" if te else "తెలుగు",
           sec=T(lang, "విభాగాలు", "Sections"), nav=nav, foot=T(lang, "ప్రకటనలు లేవు, లాగిన్ లేదు – పిల్లల కోసం", "No ads, no login – made for children"),
           par=T(lang, "తల్లిదండ్రులకు", "For parents"), priv=T(lang, "గోప్యత", "Privacy"))


def tiles_series(lang):
    return '<div class="tiles">' + "".join(
        '<a class="tile %s" href="%s" target="_blank" rel="noopener"><span class="ic">%s</span><b>%s</b><small>%s</small></a>'
        % (c, yt(k), ic, T(lang, nt, ne), T(lang, at, ae)) for k, ic, c, nt, ne, at, ae in SERIES) + "</div>"


def tiles_games(lang):
    return '<div class="tiles">' + "".join(
        '<div class="tile soon c%d"><span class="tag">%s</span><span class="ic">%s</span><b>%s</b><small>%s</small></div>'
        % (i % 4 + 1, T(lang, "త్వరలో", "Soon"), ic, T(lang, nt, ne), T(lang, at, ae)) for i, (ic, nt, ne, at, ae) in enumerate(GAMES)) + "</div>"


def home(lang):
    b = """<section class="slate"><img src="/assets/img/logo-{lang}.webp" alt="HERO పలక" width="130" height="130"><div>
<h1>{h}</h1><p>{p}</p><div class="btns"><a class="btn yt" href="{yt}" target="_blank" rel="noopener">▶ {w}</a><a class="btn ch" href="{pre}/games/">✍️ {g}</a></div></div></section>
<section style="margin-top:18px"><h2>{s}</h2>{tiles}</section>
<section class="card"><h2>{pt}</h2><ul class="ok"><li>{p1}</li><li>{p2}</li><li>{p3}</li><li>{p4}</li></ul><p><a href="{pre}/parents/">{more} →</a></p></section>""".format(
        lang=lang, pre="" if lang == "te" else "/en", yt=yt("channel"), tiles=tiles_series(lang),
        h=T(lang, "శ్రావణి & హీరో పలకతో నేర్చుకుందాం!", "Learn with Sravani & Hero Palaka!"),
        p=T(lang, "తెలుగు, English అక్షరాలు, పాటలు, కృష్ణుడి కథలు – ఆడుతూ, పాడుతూ.", "Telugu and English letters, songs and Krishna stories – through play and song."),
        w=T(lang, "YouTube లో చూడండి", "Watch on YouTube"), g=T(lang, "ఆటలు", "Games"), s=T(lang, "మా వీడియోలు", "Our videos"),
        pt=T(lang, "తల్లిదండ్రులకు", "For parents"), p1=T(lang, "ప్రకటనలు లేవు", "No ads"), p2=T(lang, "లాగిన్ అవసరం లేదు", "No login"),
        p3=T(lang, "ఏ సమాచారమూ సేకరించం", "We collect no data"), p4=T(lang, "తెలుగు సంస్కృతి, మంచి అలవాట్లు", "Telugu culture and good habits"),
        more=T(lang, "మరింత చదవండి", "Read more"))
    return page(lang, "/", "home", T(lang, "హీరో పలక – పిల్లల కోసం తెలుగు పాటలు, కథలు, ఆటలు", "HERO Palaka – Telugu songs, stories and games for kids"),
                T(lang, "శ్రావణి & హీరో పలక: తెలుగు, English అక్షరాలు, పాటలు, కృష్ణ లీలలు. ప్రకటనలు లేవు.", "Sravani & Hero Palaka: Telugu and English letters, songs, Krishna Leelalu. No ads."), b)


def videos(lang):
    b = "<h1>%s</h1><p class='lead'>%s</p>%s" % (T(lang, "వీడియోలు", "Videos"), T(lang, "ఒక series ఎంచుకోండి – YouTube లో తెరుచుకుంటుంది.", "Pick a series – it opens on YouTube."), tiles_series(lang))
    return page(lang, "/videos/", "videos", T(lang, "వీడియోలు – హీరో పలక", "Videos – HERO Palaka"), T(lang, "హీరో పలక వీడియో series", "HERO Palaka video series"), b)


def games(lang):
    b = "<h1>%s</h1><p class='lead'>%s</p>%s" % (T(lang, "ఆటలు", "Games"), T(lang, "ఫోన్‌లో, tablet లో వేలితో ఆడుకునే చిన్న ఆటలు. ఒక్కొక్కటిగా వస్తున్నాయి.", "Small finger games for phones and tablets – coming one by one."), tiles_games(lang))
    return page(lang, "/games/", "games", T(lang, "ఆటలు – హీరో పలక", "Games – HERO Palaka"), T(lang, "పిల్లల కోసం తెలుగు, English ఆటలు", "Telugu and English learning games for kids"), b)


def parents(lang):
    b = """<h1>{h}</h1><section class="card"><p>{p}</p><ul class="ok"><li>{a}</li><li>{b}</li><li>{c}</li><li>{d}</li></ul></section>
<section class="card"><h2>{yh}</h2><p>{yp}</p><div class="btns"><a class="btn yt" href="{yt}" target="_blank" rel="noopener">▶ YouTube</a></div></section>""".format(
        h=T(lang, "తల్లిదండ్రులకు", "For parents"),
        p=T(lang, "హీరో పలక మా పిల్లల కోసం మొదలుపెట్టాం: మన తెలుగు, మన కథలు, మంచి అలవాట్లు – భయం, గోల లేకుండా.", "We started HERO Palaka for our own children: our Telugu, our stories and good habits – calm and gentle."),
        a=T(lang, "ఈ site లో ప్రకటనలు లేవు, లాగిన్ లేదు", "No ads and no login on this site"),
        b=T(lang, "పిల్లల గురించి ఏ సమాచారమూ సేకరించం, cookies లేవు", "We collect no information about children – no cookies"),
        c=T(lang, "ఆటలు నెమ్మదిగా, timer లేకుండా – ఒత్తిడి లేదు", "Games are calm, with no timers"),
        d=T(lang, "స్క్రీన్ సమయం తక్కువగా ఉంచండి – print చేసుకునే పేజీలు కూడా త్వరలో", "Keep screen time short – printable sheets are coming"),
        yh="YouTube", yp=T(lang, "కొత్త వీడియోల కోసం ఛానెల్‌ను subscribe చేయండి.", "Subscribe to the channel for new videos."), yt=yt("channel"))
    return page(lang, "/parents/", "parents", T(lang, "తల్లిదండ్రులకు – హీరో పలక", "For parents – HERO Palaka"), T(lang, "ప్రకటనలు లేని పిల్లల site", "An ad-free site for children"), b)


def privacy(lang):
    b = "<h1>%s</h1><section class='card'><p>%s</p><p>%s</p><p>%s</p></section>" % (
        T(lang, "గోప్యత", "Privacy"),
        T(lang, "ఈ website ఏ వ్యక్తిగత సమాచారాన్నీ సేకరించదు. Cookies, tracking, ప్రకటనలు లేవు.", "This website collects no personal information. No cookies, tracking or ads."),
        T(lang, "ఆటలు మీ పరికరంలోనే నడుస్తాయి; ఏదీ మా దగ్గరికి రాదు.", "The games run on your device; nothing is sent to us."),
        T(lang, "YouTube links నొక్కితే YouTube వారి నియమాలు వర్తిస్తాయి.", "YouTube links are governed by YouTube's own policies."))
    return page(lang, "/privacy/", "", T(lang, "గోప్యత – హీరో పలక", "Privacy – HERO Palaka"), T(lang, "హీరో పలక గోప్యతా విధానం", "HERO Palaka privacy"), b)


def main():
    pages = {"/": home, "/videos/": videos, "/games/": games, "/parents/": parents, "/privacy/": privacy}
    urls = []
    for lang in ("te", "en"):
        for path, fn in pages.items():
            d = os.path.join(HERE, *([] if lang == "te" else ["en"]), *[p for p in path.split("/") if p])
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
                fh.write(fn(lang))
            urls.append(BASE + ("" if lang == "te" else "/en") + path)
    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n'
                 % "".join("<url><loc>%s</loc></url>\n" % u for u in urls))
    with open(os.path.join(HERE, "robots.txt"), "w") as fh:
        fh.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
    open(os.path.join(HERE, ".nojekyll"), "w").close()
    print("✅ %d pages" % len(urls))


if __name__ == "__main__":
    main()
