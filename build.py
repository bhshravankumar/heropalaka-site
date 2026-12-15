"""build.py — writes the HERO పలక website (www.heropalaka.com) into this folder: Telugu at /, English at /en/.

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


TIPS = {"te": ["నమస్తే! నేను హీరో పలకని 😊", "ఒక ఆట ఎంచుకో, కలిసి ఆడుకుందాం!", "నీళ్ళు తాగావా? 💧", "కాసేపు ఆడాక కళ్ళకు విశ్రాంతి ఇవ్వు 👀",
               "అమ్మకి, నాన్నకి ఈ రోజు ఏం నేర్చుకున్నావో చెప్పు!", "భలే! నువ్వు చాలా తెలివైనవాడివి/తెలివైనదానివి ⭐"],
        "en": ["Hello! I am Hero Palaka 😊", "Pick a game – let's play together!", "Had some water? 💧", "Rest your eyes after a little play 👀",
               "Tell amma and nanna what you learnt today!", "Well done, you are so clever ⭐"]}


def page(lang, path, tab, title, desc, body):
    te = lang == "te"
    pre = "" if te else "/en"
    other = ("/en" + path) if te else (path or "/")
    tabs = [("kids", "/kids/", "🧒", T(lang, "పిల్లలకు", "Kids")), ("parents", "/parents/", "👪", T(lang, "తల్లిదండ్రులకు", "Parents")),
            ("about", "/about/", "ℹ️", T(lang, "మా గురించి", "About")), ("search", "/search/", "🔍", T(lang, "వెతకండి", "Search"))]
    nav = "".join('<a href="%s%s"%s><span class="i">%s</span>%s</a>' % (pre, h, ' aria-current="page"' if k == tab else "", ic, n) for k, h, ic, n in tabs)
    nav += '<button type="button" data-open="menu"><span class="i">☰</span>%s</button>' % T(lang, "మరిన్ని", "More")
    menu = "".join('<a href="%s">%s</a>' % (h, n) for h, n in (
        (pre + "/", "🏠 " + T(lang, "హోమ్", "Home")), (pre + "/kids/", "🧒 " + T(lang, "ఆటలు, నేర్చుకునే apps", "Games and learning apps")),
        (pre + "/parents/", "👪 " + T(lang, "తల్లిదండ్రులకు", "For parents")), (pre + "/about/", "ℹ️ " + T(lang, "మా గురించి", "About us")),
        (pre + "/privacy/", "🔒 " + T(lang, "గోప్యత", "Privacy")), (other, "🌐 " + ("English" if te else "తెలుగు")),
        ("https://www.prakamyam.com/", "🪔 " + T(lang, "ప్రాకామ్యం (పంచాంగం)", "Prakamyam (Panchangam)"))))
    return """<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{base}{pre}{path}"><link rel="alternate" hreflang="te" href="{base}{path}"><link rel="alternate" hreflang="en" href="{base}/en{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{base}/assets/img/logo-{lang}.webp">
<meta name="theme-color" content="#FFD25E"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css"></head>
<body><a class="skip" href="#main">{skip}</a>
<header class="hd"><div class="in bar"><a class="brand" href="{pre}/"><img src="/assets/img/logo-{lang}-96.webp" alt="" width="44" height="44">{site}</a>
<a class="lang" href="{other}" hreflang="{olang}" lang="{olang}">{oname}</a></div>
<nav class="in tabs" aria-label="{sec}">{nav}</nav></header>
<main id="main" class="in">{body}</main>
<footer class="ft"><div class="in"><p>© HERO పలక · {foot}</p><p><a href="{pre}/parents/">{par}</a> · <a href="{pre}/privacy/">{priv}</a> · <a href="https://www.prakamyam.com/">ప్రాకామ్యం</a></p></div></footer>
<button class="buddy" type="button" aria-label="{bud}"><img src="/assets/img/slate-smile.svg" alt=""></button><div class="buddy-say" role="status"></div>
<dialog id="menu" class="menu"><h2>{more}</h2>{menu}<div class="row2"><button class="pb ln" data-close>✕ {close}</button></div></dialog>
<dialog id="gate"><h2>🔒 {gh}</h2><p>{gp} <b id="gq"></b></p><input id="ga" inputmode="numeric" autocomplete="off"><div class="row2"><button class="pb ln" data-close>{no}</button><button class="pb" id="gok">{ok}</button></div></dialog>
<script>
const TIPS={tips};
const $=s=>document.querySelector(s);
document.querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>$('#'+b.dataset.open).showModal());
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
let tn=0,th;const say=$('.buddy-say');
$('.buddy').onclick=()=>{{say.textContent=TIPS[tn++%TIPS.length];say.classList.remove('on');void say.offsetWidth;say.classList.add('on');clearTimeout(th);th=setTimeout(()=>say.classList.remove('on'),4000)}};
// grown-ups only: a sum before any link that leaves the site (YouTube)
let go='';document.addEventListener('click',e=>{{const a=e.target.closest('a[data-gate]');if(!a)return;e.preventDefault();
const x=3+Math.floor(Math.random()*7),y=4+Math.floor(Math.random()*6);go=a.href;$('#gq').textContent=x+' + '+y+' = ?';$('#gq').dataset.v=x+y;$('#ga').value='';$('#gate').showModal();$('#ga').focus()}});
$('#gok').onclick=()=>{{if(+$('#ga').value===+$('#gq').dataset.v){{$('#gate').close();window.open(go,'_blank','noopener')}}else{{$('#ga').value='';$('#ga').placeholder='{again}'}}}};
</script>
</body></html>
""".format(lang=lang, title=html.escape(title), desc=html.escape(desc), base=BASE, pre=pre, path=path, body=body, skip=T(lang, "ముఖ్య భాగానికి", "Skip to content"),
           site=T(lang, "హీరో పలక", "HERO Palaka"), other=other, olang="en" if te else "te", oname="English" if te else "తెలుగు",
           sec=T(lang, "విభాగాలు", "Sections"), nav=nav, menu=menu, more=T(lang, "మరిన్ని", "More"), close=T(lang, "మూసేయండి", "Close"),
           foot=T(lang, "ప్రకటనలు లేవు, లాగిన్ లేదు – పిల్లల కోసం", "No ads, no login – made for children"),
           par=T(lang, "తల్లిదండ్రులకు", "For parents"), priv=T(lang, "గోప్యత", "Privacy"), bud=T(lang, "హీరో పలక", "Hero Palaka"),
           gh=T(lang, "పెద్దవాళ్ళు మాత్రమే", "Grown-ups only"), gp=T(lang, "YouTube తెరవడానికి ఈ లెక్క చేయండి:", "To open YouTube, solve:"),
           no=T(lang, "వద్దు", "Cancel"), ok=T(lang, "తెరువు", "Open"), again=T(lang, "మళ్ళీ ప్రయత్నించండి", "Try again"),
           tips=json.dumps(TIPS[lang], ensure_ascii=False))


def ext(url, inner, cls="tile"):
    return '<a class="%s" href="%s" data-gate rel="noopener">%s</a>' % (cls, url, inner)


def tiles_series(lang):
    return '<div class="tiles">' + "".join(ext(yt(k), '<span class="ic">%s</span><b>%s</b><small>%s</small>' % (ic, T(lang, nt, ne), T(lang, at, ae)), "tile " + c)
                                          for k, ic, c, nt, ne, at, ae in SERIES) + "</div>"


def tiles_games(lang):
    return '<div class="tiles">' + "".join(
        '<div class="tile soon c%d"><span class="tag">%s</span><span class="ic">%s</span><b>%s</b><small>%s</small></div>'
        % (i % 4 + 1, T(lang, "త్వరలో", "Soon"), ic, T(lang, nt, ne), T(lang, at, ae)) for i, (ic, nt, ne, at, ae) in enumerate(GAMES)) + "</div>"


def home(lang):
    pre = "" if lang == "te" else "/en"
    b = """<section class="hello"><div class="bubble">{hi}</div><div class="stage"><img class="girl" src="/assets/img/sravani-wave.svg" alt="{sn}">
<img class="pal" src="/assets/img/slate-smile.svg" alt="{pn}"></div></section>
<div class="big"><a class="bigb k1" href="{pre}/kids/"><span class="i">🎮</span>{play}</a>{yt}
<a class="bigb k3" href="{pre}/parents/"><span class="i">👪</span>{par}</a><a class="bigb k4" href="{pre}/about/"><span class="i">ℹ️</span>{ab}</a></div>""".format(
        pre=pre, sn=T(lang, "శ్రావణి", "Sravani"), pn=T(lang, "హీరో పలక", "Hero Palaka"),
        hi=T(lang, "నమస్తే! మేము శ్రావణి & హీరో పలక. రా, ఆడుకుందాం!", "Hello! We are Sravani & Hero Palaka. Come, let's play!"),
        play=T(lang, "ఆడుకుందాం", "Let's play"), par=T(lang, "తల్లిదండ్రులకు", "Parents"), ab=T(lang, "మా గురించి", "About us"),
        yt=ext(yt("channel"), '<span class="i">▶️</span>' + T(lang, "వీడియోలు", "Videos"), "bigb k2"))
    return page(lang, "/", "", T(lang, "హీరో పలక – పిల్లల కోసం తెలుగు పాటలు, కథలు, ఆటలు", "HERO Palaka – Telugu songs, stories and games for kids"),
                T(lang, "శ్రావణి & హీరో పలక: తెలుగు, English అక్షరాలు, పాటలు, కృష్ణ లీలలు. ప్రకటనలు లేవు.", "Sravani & Hero Palaka: Telugu and English letters, songs, Krishna Leelalu. No ads."), b)


def kids(lang):
    b = """<div class="pagehead"><img src="/assets/img/sravani-point.svg" alt=""><div><h1>{h}</h1><p class="lead">{p}</p></div></div>
{games}<h2 style="margin-top:22px">▶️ {v}</h2>{series}""".format(h=T(lang, "ఆటలు, నేర్చుకుందాం", "Games and learning"),
        p=T(lang, "ఒకటి ఎంచుకో!", "Pick one!"), games=tiles_games(lang), v=T(lang, "మా వీడియోలు", "Our videos"), series=tiles_series(lang))
    return page(lang, "/kids/", "kids", T(lang, "పిల్లలకు – ఆటలు, నేర్చుకునే apps – హీరో పలక", "For kids – games and learning apps – HERO Palaka"),
                T(lang, "పిల్లల కోసం తెలుగు, English ఆటలు", "Telugu and English learning games for kids"), b)


def parents(lang):
    b = """<h1>{h}</h1><section class="card"><h2>{mh}</h2><p>{p}</p><ul class="ok"><li>{a}</li><li>{b}</li><li>{c}</li><li>{d}</li><li>{e}</li></ul></section>
<section class="card"><h2>{th}</h2><ul class="ok"><li>{t1}</li><li>{t2}</li><li>{t3}</li></ul></section>
<section class="card"><h2>▶️ YouTube</h2><p>{yp}</p>{series}</section>""".format(
        h=T(lang, "తల్లిదండ్రులకు", "For parents"), mh=T(lang, "మా లక్ష్యం", "Our promise"),
        p=T(lang, "మన తెలుగు, మన కథలు, మంచి అలవాట్లు – ప్రశాంతంగా, ఆడుతూ నేర్చుకునేలా.", "Our Telugu, our stories and good habits – learnt calmly, through play."),
        a=T(lang, "ప్రకటనలు లేవు", "No ads"), b=T(lang, "లాగిన్ లేదు, పిల్లల సమాచారం ఏదీ సేకరించం, cookies లేవు", "No login; we collect no information about children; no cookies"),
        c=T(lang, "ఆటల్లో timer లు, ఒత్తిడి లేవు – తప్పు చేస్తే ప్రోత్సాహమే", "No timers or pressure in games – mistakes get encouragement"),
        d=T(lang, "YouTube లాంటి బయటి links కి ముందు 'పెద్దవాళ్ళు మాత్రమే' లెక్క", "A grown-ups-only sum before any link that leaves the site"),
        e=T(lang, "అన్నీ ఉచితం", "Everything is free"),
        th=T(lang, "కొన్ని సూచనలు", "A few suggestions"),
        t1=T(lang, "చిన్న పిల్లలతో కలిసి కూర్చుని ఆడండి – కలిసి నేర్చుకుంటే ఎక్కువ గుర్తుంటుంది", "Sit and play together with young children – learning together sticks"),
        t2=T(lang, "కాసేపు ఆడాక విరామం ఇవ్వండి; ఆరుబయట ఆటలూ ముఖ్యమే", "Take breaks after a short while; outdoor play matters too"),
        t3=T(lang, "print చేసుకునే దిద్దే పేజీలు త్వరలో – screen లేకుండా సాధన", "Printable tracing sheets are coming – practice without a screen"),
        yp=T(lang, "మా వీడియో series:", "Our video series:"), series=tiles_series(lang))
    return page(lang, "/parents/", "parents", T(lang, "తల్లిదండ్రులకు – హీరో పలక", "For parents – HERO Palaka"), T(lang, "ప్రకటనలు లేని పిల్లల site – మా లక్ష్యం", "An ad-free site for children – our promise"), b)


def about(lang):
    b = """<div class="pagehead"><img src="/assets/img/sravani-namaste.svg" alt=""><div><h1>{h}</h1></div></div>
<section class="card"><p>{p1}</p><p>{p2}</p><p>{p3}</p></section>""".format(
        h=T(lang, "మా గురించి", "About us"),
        p1=T(lang, "హీరో పలక ఒక తెలుగు కుటుంబం మొదలుపెట్టిన చిన్న ప్రయత్నం: మన పిల్లలు మన భాషను, మన కథలను ఆనందంగా నేర్చుకోవాలని.", "HERO Palaka is a small effort started by a Telugu family: so that our children learn our language and our stories with joy."),
        p2=T(lang, "శ్రావణి ఒక చిన్న పాప. హీరో ఆమె మాట్లాడే మాయ పలక – అక్షరాలు రాస్తుంది, పాటలు పాడుతుంది, కథలు చెబుతుంది.", "Sravani is a little girl. Hero is her magic talking slate – it writes letters, sings songs and tells stories."),
        p3=T(lang, "వీడియోలు, ఆటలు అన్నీ మేమే తయారుచేస్తాం – బొమ్మలు, పాటలు, గొంతు కూడా.", "We make every video and game ourselves – the drawings, the songs and the voices."))
    return page(lang, "/about/", "about", T(lang, "మా గురించి – హీరో పలక", "About us – HERO Palaka"), T(lang, "శ్రావణి & హీరో పలక ఎవరు", "Who Sravani & Hero Palaka are"), b)


def search(lang):
    items = [{"ic": ic, "t": T(lang, nt, ne), "s": T(lang, at, ae), "u": ""} for ic, nt, ne, at, ae in GAMES]
    items += [{"ic": ic, "t": T(lang, nt, ne), "s": T(lang, at, ae), "u": yt(k)} for k, ic, c, nt, ne, at, ae in SERIES]
    b = """<div class="pagehead"><img src="/assets/img/sravani-think.svg" alt=""><div><h1>{h}</h1></div></div>
<input id="q" type="search" placeholder="{ph}" autocomplete="off"><div class="res" id="res"></div>
<script>const IT={items};const soon='{soon}';
function show(){{const q=document.getElementById('q').value.trim().toLowerCase();document.getElementById('res').innerHTML=IT.filter(x=>!q||(x.t+' '+x.s).toLowerCase().includes(q)).map(x=>
(x.u?'<a href="'+x.u+'" data-gate>':'<a href="#" onclick="return false">')+'<span class="ic">'+x.ic+'</span><span><b>'+x.t+'</b><br><small>'+x.s+(x.u?'':' · '+soon)+'</small></span></a>').join('')}}
document.getElementById('q').oninput=show;show();</script>""".format(h=T(lang, "వెతకండి", "Search"), ph=T(lang, "ఉదా: అక్షరాలు, కృష్ణ, పాటలు", "e.g. letters, Krishna, songs"),
                                                                      items=json.dumps(items, ensure_ascii=False), soon=T(lang, "త్వరలో", "soon"))
    return page(lang, "/search/", "search", T(lang, "వెతకండి – హీరో పలక", "Search – HERO Palaka"), T(lang, "హీరో పలక ఆటలు, వీడియోలు వెతకండి", "Search HERO Palaka games and videos"), b)


def privacy(lang):
    b = "<h1>%s</h1><section class='card'><p>%s</p><p>%s</p><p>%s</p></section>" % (
        T(lang, "గోప్యత", "Privacy"),
        T(lang, "ఈ website ఏ వ్యక్తిగత సమాచారాన్నీ సేకరించదు. Cookies, tracking, ప్రకటనలు లేవు.", "This website collects no personal information. No cookies, tracking or ads."),
        T(lang, "ఆటలు మీ పరికరంలోనే నడుస్తాయి; ఏదీ మా దగ్గరికి రాదు.", "The games run on your device; nothing is sent to us."),
        T(lang, "YouTube links నొక్కితే YouTube వారి నియమాలు వర్తిస్తాయి.", "YouTube links are governed by YouTube's own policies."))
    return page(lang, "/privacy/", "", T(lang, "గోప్యత – హీరో పలక", "Privacy – HERO Palaka"), T(lang, "హీరో పలక గోప్యతా విధానం", "HERO Palaka privacy"), b)


def main():
    pages = {"/": home, "/kids/": kids, "/parents/": parents, "/about/": about, "/search/": search, "/privacy/": privacy}
    for old in ("videos", "games", "en/videos", "en/games"):
        shutil.rmtree(os.path.join(HERE, old), ignore_errors=True)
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
