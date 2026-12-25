"""build.py — writes the HERO Palaka website (www.heropalaka.com) into this folder: for small children, so pictures before words.

    python3 build.py

Every page is one screen: logo + name, YouTube and search at the top; kids, parents and settings at the foot, icons only, a circle round the chosen one
(owner, 17 Dec 2026). Change the YouTube link in LINKS below. Visits are counted by our own small counter (STATS_URL, totals only, nobody tracked) – owner, 19 Dec 2026; Google Analytics without cookies only while STATS_URL is empty.
"""
import hashlib
import html
import json
import os
import re

import art
import bank
import hindi
import langs
import sci
import pictures
import telugu

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://www.heropalaka.com"

# the YouTube channel – put the real link here (empty = a search for the channel's name)
LINKS = {"channel": "https://www.youtube.com/@heropalakatelugustories"}
GA_ID = "G-QTJC87BFDD"
# Our own visit counter (owner, 19 Dec 2026): paste the Google Apps Script "Web app" URL here. While it is empty, Google Analytics (above id) is used.
# It sends only: page, seconds on the page, where the visit came from, phone/tablet/computer. No name, IP, cookie or device id.
STATS_URL = "https://script.google.com/macros/s/AKfycbyPKyG8TRm7-MBK-OXh67piQks2FpVgHLDP6gvsO9wCgjU8nrO9od4p4_76vlJgXfDDow/exec"
STATS = ('<script>(function(){var U=window.HPSTATS="%s",h=location.hostname;if(!U||!/heropalaka\\.com$/.test(h))return;'
         'function S(m){m.p=location.pathname.toLowerCase();try{navigator.sendBeacon(U,JSON.stringify(m))}catch(e){}}'
         'var n=1;try{n=sessionStorage.hp?0:1;sessionStorage.hp=1}catch(e){}'
         'var r=document.referrer,f="direct";if(r&&r.indexOf(h)<0){f=/google\\./.test(r)?"google":/youtube\\.|youtu\\.be/.test(r)?"youtube":/whatsapp/.test(r)?"whatsapp":/facebook|instagram|t\\.co|twitter|x\\.com|telegram/.test(r)?"social":"other"}else if(r)f="in";'
         'var w=Math.min(screen.width,screen.height),d=w<600?"phone":w<1000&&matchMedia("(pointer:coarse)").matches?"tablet":w<1000?"phone":"computer";'
         'S({t:"v",n:n,r:f,d:d});'
         'var on=Date.now(),seen=0,done=0;function add(){if(on){seen+=Date.now()-on;on=0}}'
         'document.addEventListener("visibilitychange",function(){if(document.hidden)add();else on=Date.now()});'
         'function bye(){if(done)return;done=1;add();S({t:"l",s:Math.round(seen/1000)})}addEventListener("pagehide",bye)})()</script>') % STATS_URL
GA = ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
      'gtag("consent","default",{analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});'
      'gtag("js",new Date());gtag("config","%s",{allow_google_signals:false,allow_ad_personalization_signals:false});'
      'if(/heropalaka\\.com$/.test(location.hostname)){var s=document.createElement("script");s.async=1;s.src="https://www.googletagmanager.com/gtag/js?id=%s";document.head.appendChild(s)}</script>') % (GA_ID, GA_ID)
if STATS_URL:
    GA = STATS
UPI = 'iamsravansharma@ybl'      # donations (owner, 18 Dec 2026): only here and on the Parents page – never inside a game
UPI_URL = 'upi://pay?pa=iamsravansharma@ybl&pn=HERO%20Palaka&cu=INR&tn=Support%20HERO%20Palaka'


def yt():
    return LINKS["channel"] or "https://www.youtube.com/results?search_query=HERO+Palaka+Telugu"


def svg(p, more=""):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"%s>%s</svg>' % (more, p)


IC = {
    "kids": svg('<circle cx="12" cy="12.5" r="8.5"/><path d="M8.5 15q3.5 3.2 7 0M9 11h.01M15 11h.01M10 4.5q2-2.5 4.5-1.5"/>'),
    "parents": svg('<circle cx="8.5" cy="7.5" r="3.2"/><circle cx="17" cy="9.5" r="2.4"/><path d="M2.5 20v-1.5a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5V20M16 14.600h1.600a4 4 0 0 1 4 4V20"/>'),
    # the official YouTube icon (owner, 22 Dec 2026: top bar = logo + Sravani on the left, YouTube icon + "HERO Palaka" on the right; icon only links to our channel, unaltered, with clear space)
    "ytc": '<svg viewBox="0 0 28 20" aria-hidden="true"><path d="M27.4 3.1A3.5 3.5 0 0 0 25 .6C22.8 0 14 0 14 0S5.2 0 3 .6A3.5 3.5 0 0 0 .6 3.1C0 5.3 0 10 0 10s0 4.7.6 6.9A3.5 3.5 0 0 0 3 19.4C5.2 20 14 20 14 20s8.8 0 11-.6a3.5 3.5 0 0 0 2.4-2.5C28 14.7 28 10 28 10s0-4.7-.6-6.9z" fill="#FF0000"/><path d="M11.2 14.3 18.5 10l-7.3-4.3z" fill="#fff"/></svg>',
    "yt": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="5" width="21" height="14.5" rx="4.5" fill="#E62117"/><path d="M10 9v6.500l5.5-3.25z" fill="#fff"/></svg>',
    "love": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5C5 15.8 2.5 12.3 3.1 8.6 3.7 5 7.8 3.6 12 7.2 16.2 3.6 20.3 5 20.9 8.6c.6 3.7-1.9 7.2-8.9 11.9z" fill="#F0546A"/></svg>',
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
        ("A", "ABC", "/english/tracing/capital/", "capital", 26, "capital letters alphabet tracing abcd big"), ("a", "abc", "/english/tracing/small/", "small", 26, "small letters alphabet tracing abcd"),
        ("Aa", "Aa", "/english/tracing/pairs/", "pairs", 52, "capital and small letters together"),
        ("picture", "Words", "/english/words/", "words", 368, "first words animals birds fruits vegetables flowers vehicles body home clothes toys music sports space planets"), ("🌸", "Flowers", "/english/words/#flowers", "", 0, "flowers rose lotus jasmine marigold sunflower"), ("🪐", "Space", "/english/words/#space", "", 0, "planets grahalu sun moon earth mars jupiter saturn space"),
        ("🦁", "Animals", "/english/words/#animals", "", 0, "animals wild farm birds sea"), ("🔎", "Word search", "/english/word-search/", "wsearch", 50, "word search find words grid spelling"),
        ("🔠", "Letter grid", "/play/letter-grid/", "lgrid", 50, "letter grid find letters abc 123 telugu"), ("✍️", "My name", "/english/my-name/", "", 0, "write my name tracing peru"), ("sound", "Phonics", "", "", 0, "letter sounds")]),
    ("Maths", "#4CAF6A", "#2E7F48", [
        ("123", "123", "/numbers/tracing/digits/", "digits", 10, "numbers tracing 0 9"), ("count", "Count", "/numbers/count/", "count", 20, "counting numbers 1 to 20"),
        ("➕", "Add", "/maths/add/", "add", 50, "addition plus add sums maths"), ("➖", "Take away", "/maths/take-away/", "minus", 50, "subtraction minus take away maths"),
        ("⚖️", "More or less", "/maths/more-less/", "compare", 50, "more less compare bigger smaller greater maths"), ("➗", "Share", "/maths/share/", "share", 50, "share division divide equal fair maths"),
        ("📏", "Measure", "/maths/measure/", "measure", 50, "measure long short tall heavy light compare maths"), ("✖️", "Groups", "/maths/groups/", "groups", 50, "groups multiplication times tables equal groups maths"),
        ("shadow", "Shadows", "/play/shadows/", "shadow", 50, "shadow match")]),
    ("Play", "#E86A7A", "#B8404F", [
        ("🚗", "Palaka Ride", "/play/ride/", "ride", 60, "car ride game levels counting plus minus letters road trip palaka"),
        ("🏀", "Ball Badshah", "/play/ball-badshah/", "ball", 60, "ball badshah baadshah bowling cricket basketball sports game jewels"),
        ("find", "Find it", "/play/find/", "find", 60, "find seek hidden pictures letters numbers flowers animals look"), ("paint", "Colouring", "/play/colouring/", "paint", 40, "draw colour paint animals coloring"), ("jigsaw", "Puzzle", "/play/puzzle/", "puzzle", 40, "jigsaw animals pieces"),
        ("cards", "Memory", "/play/memory/", "memory", 50, "memory game pairs cards"), ("🤔", "Odd one out", "/play/odd-one-out/", "odd", 50, "odd one out different"),
        ("❓", "What next", "/play/what-next/", "next", 50, "pattern what comes next"), ("👀", "Spot it", "/play/spot/", "spot", 50, "spot the difference"), ("🐰", "Maze", "/play/maze/", "maze", 50, "maze way path"), ("🔢", "Dots", "/play/dots/", "dots", 50, "dot to dot connect numbers join"), ("✳️", "Rangoli", "/play/rangoli/", "muggu", 50, "rangoli muggu kolam dots draw sankranti diwali"), ("music", "Rhymes", "", "", 0, "songs"), ("book", "Stories", "", "", 0, "picture stories")]),
    ("తెలుగు", "#F0A030", "#9A6200", [
        ("అ", "అ ఆ ఇ", "/telugu/tracing/achulu/", "achulu", 16, "telugu letters aksharalu achulu vowels tracing write"), ("క", "క ఖ గ", "/telugu/tracing/hallulu/", "hallulu", 36, "telugu letters aksharalu hallulu consonants tracing write"), ("కా", "గుణింతాలు", "/telugu/guninthalu/ka/", "gun-ka", 15, "telugu guninthalu ka kaa ki kee matra"), ("❓", "ఏది కి?", "/telugu/guninthalu/game/", "gun", 50, "telugu guninthalu game matra which"), ("sound", "వినండి", "", "", 0, "telugu listen words"),
        ("lotus", "పద్యాలు", "", "", 0, "telugu padyalu slokalu"), ("lamp", "పండుగలు", "", "", 0, "telugu festivals sankranti ugadi diwali")]),
    ("हिंदी", "#E0457B", "#A82858", [
        ("अ", "अ आ इ", "/hindi/tracing/swar/", "swar", 13, "hindi letters swar vowels tracing akshar"), ("क", "क ख ग", "/hindi/tracing/vyanjan/", "vyanjan", 36, "hindi letters vyanjan consonants tracing"),
        ("picture", "शब्द", "/hindi/words/", "hiwords", 117, "hindi words shabd pictures phonetics animals fruits"), ("🔎", "शब्द खोज", "/hindi/word-search/", "hiws", 50, "hindi word search shabd khoj"),
        ("🔠", "अ grid", "/play/letter-grid/#hi", "", 0, "hindi letter grid find")]),
    ("Basics", "#8E6CD9", "#5E43A6", [
        ("lines", "Lines", "/english/tracing/lines/", "lines", 8, "tracing standing sleeping slanting line pattern"), ("curves", "Curves", "/english/tracing/curves/", "curves", 8, "tracing circles zigzag wave pattern"),
        ("colours", "Colours", "/english/colours/", "colours", 10, "colors names sort"), ("shapes", "Shapes", "/english/words/#shapes", "", 0, "circle square triangle")]),
    ("Science", "#13A39A", "#0C6E68", [
        ("🌱", "Grow", "/science/grow/", "grow", 50, "plant grow seed water sun life cycle butterfly egg science"), ("🐶", "Living or not", "/science/living/", "living", 50, "living non living things science"),
        ("💧", "Float or sink", "/science/float-sink/", "float", 50, "float sink water science experiment"), ("🌦️", "Weather", "/science/weather/", "weather", 50, "weather sunny rainy cold clothes seasons science"),
        ("🐒", "Animal homes", "/science/animals/", "homes", 50, "animal homes where live food eat science"), ("👂", "Five senses", "/science/senses/", "senses", 50, "five senses eyes ears nose tongue touch body science"),
        ("🥦", "Healthy food", "/science/healthy-food/", "food", 50, "healthy food junk fruit vegetables science"), ("🧲", "Magnet", "/science/magnet/", "magnet", 50, "magnet iron pull science experiment")]),
]
# the kids' page, top to bottom (owner, 23 Dec 2026): basics, English, numbers, Telugu, Hindi, play – and the Palaka Ride card under play.
# Only three languages from now on: English, Telugu, Hindi (the owner can look after these himself); the other 16 pages now lead home.
HOME = [(5, "sun"), (0, "balloon"), (1, "fish"), (3, "kite"), (4, "sun"), (6, "fish"), (2, "balloon")]
LANGS_ON = []      # langs.LANGS (Tamil … Sindhi) are switched off – owner, 23 Dec 2026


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
<meta name="theme-color" content="#FFF6DC"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<link rel="stylesheet" href="{css}">{ga}</head>
<body{cls}><header class="top"><a class="brand" href="/" aria-label="HERO Palaka – home"><img src="/assets/img/logo-mark-96.webp" alt="" width="48" height="48"></a>
<a class="ytb" href="{yt}" data-gate rel="noopener" aria-label="HERO Palaka on YouTube">{i_ytc}<span>HERO Palaka</span></a><button class="srv" type="button" id="srv" aria-label="Sravani">{srv}</button></header>
<main id="main">{body}</main>
<nav class="dock" aria-label="Menu"><a class="dk" href="/" aria-label="Kids"{c_kids}>{i_kids}<span>Kids</span></a><a class="dk" href="/parents/" aria-label="Parents"{c_parents}>{i_parents}<span>Parents</span></a><a class="ico" href="/search/"{c_find} aria-label="Search">{i_find}</a><button class="ico" type="button" id="cog" aria-label="Settings">{i_set}</button><button class="ico" type="button" id="love" aria-label="Free for kids, forever">{i_love}</button></nav>
<dialog id="lovebox" aria-label="Free for kids, forever"><div class="dh"><h2>❤️ Free for kids, forever</h2><button type="button" class="ico" data-close aria-label="Close">{i_close}</button></div>{give}</dialog>
<dialog id="hpset" aria-label="Settings"><div class="dh"><h2>Settings</h2><button type="button" class="ico" data-close aria-label="Close">{i_close}</button></div>
<fieldset class="lvl"><legend>Finger path</legend><p>How close to the line your child's finger must stay while writing.</p>{lv}</fieldset>{opts}</dialog>
<dialog id="gate" aria-label="Parents"><div class="dh"><h2>Parents: <b id="gq"></b></h2><button type="button" class="ico" data-close aria-label="Close">{i_close}</button></div>
<div class="gr"><input id="ga" inputmode="numeric" autocomplete="off" aria-label="Answer"><button type="button" class="ico go" id="gok" aria-label="OK">{i_next}</button></div></dialog>
<script src="{js}"></script>
</body></html>
""".format(ga=GA, lang=lang, pic=pic, title=html.escape(title), desc=html.escape(desc), base=BASE, path=path, body=body, srv=sravani(), yt=yt(), css=ver("site.css"), js=ver("site.js"), cls=' class="app"' if app else "",
           c_kids=on("kids"), i_love=IC["love"], give=give(), c_parents=on("parents"), c_find=on("find"), i_close=IC["close"], i_next=IC["next"], i_yt=IC["yt"], i_ytc=IC["ytc"], i_find=IC["find"], i_kids=IC["kids"], i_parents=IC["parents"], i_set=IC["set"],
           opts="".join('<label class="opt"><span><b>%s</b><small>%s</small></span><input type="checkbox" role="switch" data-k="%s"></label>' % (t, d, k) for k, t, d in (
               ("voice", "Voice", "Says the letters, numbers and words aloud."), ("sound", "Sounds", "The small ting when something is right."),
               ("demo", "Show how to write", "A finger writes the letter once, then your child tries."), ("arrows", "Arrows", "Little arrows on the letter show which way to go."),
               ("cheer", "Sravani cheers", "She claps when your child gets it right."), ("ytLock", "Lock YouTube", "Off: the YouTube button opens our channel. On: a small sum for parents comes first."))),
           lv="".join('<label><input type="radio" name="lvl" value="%s"><span><svg viewBox="0 0 80 34" aria-hidden="true"><path d="M8 17H72" stroke="#BFDDF3" stroke-width="%d" stroke-linecap="round"/><path d="%s" fill="none" stroke="#F08C1A" stroke-width="3" stroke-linecap="round"/></svg><b>%s</b><small>%s</small></span></label>' % x for x in (
               ("easy", 28, "M8 17Q20 2 32 18T56 20T72 14", "Easy", "Age 2–3. Going outside a little is fine."), ("normal", 18, "M8 17Q20 8 32 18T56 19T72 16", "Normal", "Age 4–5. Stay near the line."), ("hard", 8, "M8 17Q20 14 32 17T56 18T72 17", "Neat", "Age 5+. Stay on the line."))))


def share_row(path="/", text="Free Telugu, Hindi, ABC and number games for kids – no ads, no sign-ups"):
    """share in one tap: WhatsApp, Facebook, X, Telegram, e-mail (plain links, nothing loaded from them)"""
    import urllib.parse as U
    url = BASE + path
    q = lambda v: U.quote(v, safe="")  # noqa: E731
    icons = [
        ("WhatsApp", "https://wa.me/?text=" + q(text + " " + url), '<circle cx="12" cy="12" r="11" fill="#25D366"/><path d="M7 17.5l.9-2.9a5.6 5.6 0 1 1 2.2 2.1z" fill="none" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/><path d="M10 9.6c.2 1.6 1.6 3.3 3.4 3.9l.8-.8 1.2.6-.3 1.1c-2.7.2-5.6-2.6-5.5-5.3l1.1-.3.6 1.2z" fill="#fff"/>'),
        ("Facebook", "https://www.facebook.com/sharer/sharer.php?u=" + q(url), '<circle cx="12" cy="12" r="11" fill="#1877F2"/><path d="M13.2 19v-5.6h1.9l.3-2.2h-2.2V9.8c0-.6.2-1.1 1.1-1.1h1.2V6.8a16 16 0 0 0-1.8-.1c-1.8 0-3 1.1-3 3.1v1.4H8.8v2.2h1.9V19z" fill="#fff"/>'),
        ("X", "https://twitter.com/intent/tweet?text=" + q(text) + "&url=" + q(url), '<circle cx="12" cy="12" r="11" fill="#111"/><path d="M7.5 7h2.8l6.2 10h-2.8zM16.3 7l-3.4 3.9M7.7 17l3.4-3.9" stroke="#fff" stroke-width="1.4" fill="none"/>'),
        ("Telegram", "https://t.me/share/url?url=" + q(url) + "&text=" + q(text), '<circle cx="12" cy="12" r="11" fill="#2AABEE"/><path d="M6 11.6l11-4.3-1.8 9.6-3.4-2.6-1.7 1.6.2-2.6 4.4-4-5.6 3.3z" fill="#fff"/>'),
        ("E-mail", "mailto:?subject=" + q("HERO Palaka – free learning games for kids") + "&body=" + q(text + "\n" + url), '<circle cx="12" cy="12" r="11" fill="#F08C1A"/><rect x="6.5" y="8" width="11" height="8" rx="1.2" fill="#fff"/><path d="M6.8 8.5l5.2 4 5.2-4" fill="none" stroke="#F08C1A" stroke-width="1.2"/>'),
    ]
    return '<div class="shr">%s</div>' % "".join('<a href="%s" target="_blank" rel="noopener" aria-label="Share on %s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><span>%s</span></a>' % (html.escape(u), n, i, n) for n, u, i in icons)


def give():
    """the ❤️ card: free for kids, share in one tap, and (for the grown-ups) a way to support us – a UPI button and its QR, the ID itself is not printed"""
    return ('<p class="gvn" hidden>👀 <b></b> views so far</p><p class="gv1">No ads, no sign-ups, no subscriptions.<br>Made with love by a small family team.</p>%s'
            '<div class="give"><h3>💛 Support HERO Palaka</h3><p>Does it help your child? Any amount helps us make more.</p>'
            '<a class="paynow" href="%s">💛 Support with UPI</a><p class="small onphone">Opens GPay, PhonePe, Paytm or any UPI app.</p>'
            '<div class="oncomp"><p class="small">Scan with your phone:</p><img src="/assets/img/upi-qr.svg" width="150" height="150" alt="UPI QR code to support HERO Palaka"></div></div>') % (share_row(), html.escape(UPI_URL))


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
            '<div class="hp"><p>Write ABC, అ ఆ ఇ and numbers, count, learn first words and colours, paint and solve puzzles.</p><p><b>Ages 2–6</b><b>Free forever</b><b>No ads</b><b>No sign-ups</b></p></div></div>'
            '<div class="crayon" aria-hidden="true"><svg class="pencl" viewBox="0 0 40 40"><g stroke="#3A2A26" stroke-width="2.5" stroke-linejoin="round"><path d="M3 37L8 23L17 32Z" fill="#FFE0BD"/><path d="M8 23L27 4L36 13L17 32Z" fill="#F7861B"/><path d="M3 37L5 31L9 35Z" fill="#3A2A26"/></g></svg></div>') % (sc[0][1], slate)


def home():
    # the card of the ride: the road of the game itself, one place after another (site.js turns them), the car on it
    ride = ('<a class="ridecard" href="/play/ride/" aria-label="Palaka Ride – play"><img class="sc1 on" src="/assets/img/ride-1.webp" alt="" width="1000" height="420" loading="lazy">'
            + "".join('<img class="sc1" data-src="/assets/img/ride-%d.webp" alt="" width="1000" height="420">' % k for k in range(2, 6))
            + '<span class="rcar"><img src="/assets/img/ride-car.webp" alt="" width="360" height="306" loading="lazy"></span><span class="rtx"><b>Palaka <i>Ride</i></b></span><em>▶</em></a>')
    b = '<div class="in"><h1 class="sr">HERO Palaka – learning games for kids</h1>' + hello() + "".join(
        '<section style="--k:%s;--kd:%s"><h2><a class="hl" href="%s">%s</a><button type="button" class="pal %s" aria-label="%s">%s</button></h2><div class="g">%s</div></section>' % (c, d, {x[1]: x[0] for x in CATS}[n], t, f, f, art.FRIENDS[f], "".join(circle(x) for x in its)) for n, f in HOME for t, c, d, its in [SECTIONS[n]]) + '<div class="crayon quiet" aria-hidden="true"></div>' + ride + "</div>"
    b += '<script src="%s" defer></script>' % ver("lines.js")      # the separator lines, a new one each time
    b += '<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": "HERO Palaka", "url": BASE + "/", "inLanguage": ["en", "te", "hi"]},
        {"@type": "Organization", "name": "HERO Palaka", "url": BASE + "/", "logo": BASE + "/apple-touch-icon.png", "sameAs": [LINKS["channel"]]}]}, ensure_ascii=False)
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
GROWN["swar"] = GROWN["vyanjan"] = ("Hindi letters hang from a head line (शिरोरेखा). As at school, the child writes the body of the letter first, then the standing line (खड़ी पाई), "
                                     "and the head line last, left to right. Say the letter and its word as they write.")
GROWN["hallulu"] = ("First the round body of the letter, then the tick on top (తలకట్టు), then any small mark below. Many letters share one body: ద ధ థ, ప ఫ, న స – teach those together. "
                    "ఙ, ఞ and ఱ are rarely used today; leave them for later.")
TELUGU_PAGES = [("achulu", "అ ఆ ఇ", "అ ఆ ఇ – Telugu Vowels", "Trace the 16 Telugu vowels, అ to అః. Start where Hero sits, follow the arrows.", telugu.ACHULU, []),
                ("hallulu", "క ఖ గ", "క ఖ గ – Telugu Consonants", "Trace the 36 Telugu consonants, క to ఱ. Start where Hero sits, follow the arrows.", telugu.HALLULU, [])]


# ───────── the game pages: the slate fills the screen, two rows at the foot ─────────
HINDI_PAGES = [("swar", "अ आ इ", "अ आ इ – Hindi Vowels (स्वर)", "Trace the 13 Hindi vowels, अ to अः. Body first, then the standing line, the head line last.", hindi.SWAR, []),
               ("vyanjan", "क ख ग", "क ख ग – Hindi Consonants (व्यंजन)", "Trace the Hindi consonants, क to ज्ञ. Body first, then the standing line, the head line last.", hindi.VYANJAN, [])]
SETS = [(x, "/english/tracing/") for x in TRACE_PAGES] + [(x, "/numbers/tracing/") for x in NUMBER_PAGES] + [(x, "/telugu/tracing/") for x in TELUGU_PAGES] + [(x, "/hindi/tracing/") for x in HINDI_PAGES]      # in the order children meet them
SETIC = {"lines": "lines", "curves": "curves", "capital": "A", "small": "a", "pairs": "Aa", "digits": "1", "achulu": "అ", "hallulu": "క", "swar": "अ", "vyanjan": "क"}
AFTER = {"digits": "/numbers/count/", "vyanjan": "/play/colouring/"}      # where the trophy leads, when it is not the next set

SEO = {  # what parents type into a search → title, description
    "swar": ("हिंदी स्वर अ आ इ ई – Hindi vowels tracing game for kids", "अ से अः तक 13 स्वर उंगली से लिखें: पहले अक्षर, फिर खड़ी पाई, आख़िर में शिरोरेखा। Free online Hindi letters game, with printable worksheets."),
    "vyanjan": ("हिंदी व्यंजन क ख ग घ – Hindi consonants tracing game", "क से ज्ञ तक व्यंजन उंगली से लिखें। Free online Hindi letters game for kids, with printable worksheets."),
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
    if sl in ("swar", "vyanjan"):
        data["lang"] = "hi"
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


def game(path, title, page_title, desc, stage, bar, data, js, nxt, sheet="", lang="en"):
    """one screen: the game, then its row"""
    b = """<h1 class="sr">%s</h1><section class="play"><div class="stage %s">%s<div id="burst" aria-hidden="true"></div><button type="button" class="bignext" id="next2" aria-label="Next" hidden>%s</button>%s</div><div class="bar">%s</div></section>
<p id="hint" class="sr" role="status"></p>%s<script>window.GAME=%s;</script><script src="%s" defer></script>""" % (
        title, js, stage, IC["next"], sheet, bar, DONE.format(i_again=IC["again"], i_next=IC["next"], nxt=nxt), json.dumps(data, ensure_ascii=False, separators=(",", ":")), ver(js + ".js"))
    return page(path, "kids", page_title + " – HERO Palaka", desc, b, True, lang=lang)


DONE = """<dialog id="lvdone" aria-label="All done"><div class="cup"><span class="svbig"></span>🏆</div><p class="stars" id="cstars"></p><div class="dr"><button type="button" class="ico" data-close aria-label="Stay here">{i_again}</button><a class="ico go" href="{nxt}" autofocus aria-label="Next">{i_next}</a></div></dialog>"""
ICB = '<button type="button" class="ico" id="%s" aria-label="%s">%s</button>'
CUR = '<button type="button" class="cur" id="open" aria-label="Choose" aria-expanded="false"><b id="now"></b>%s</button>'


PICS = pictures.all_pics()


def bank_sets():
    """every group of the bank with its pictures (an emoji, or our own drawing)"""
    return [{"n": n, "i": i, "k": k, "f": bank.FAMILY.get(k, k), "w": [dict({"n": w, "p": e or PICS[w]}, **({"c": c} if c else {})) for w, e, c in its]} for n, i, k, its in bank.GROUPS]


def find_page():
    modes = [("mix", "🎲"), ("flowers", "🌸"), ("animals", "🐘"), ("birds", "🦜"), ("sea", "🐳"), ("bugs", "🐞"), ("fruits", "🍎"), ("veg", "🥕"), ("space", "🪐"), ("travel", "🚌"),
             ("toys", "🧸"), ("shapes", "🔺"), ("num", "123"), ("cap", "ABC"), ("small", "abc"), ("te", "అ"), ("hi", "अ"), ("col", "🎨")]
    te = [x["n"] for x in telugu.ACHULU + telugu.HALLULU if len(x["n"]) == 1]
    data = {"key": "find", "groups": bank_sets(), "te": te, "hi": [x["n"] for x in hindi.SWAR + hindi.VYANJAN if len(x["n"]) == 1], "modes": modes, "cols": {k: c for k, (_n, c, _t) in zip("rbgyopunkw", COLOURS)}}
    sh = ('<div class="sh" id="pick" hidden><div class="tabs big wrap">%s</div><div class="tabs lvls">%s</div></div>' % (
        "".join('<button type="button" class="ico" data-m="%s" aria-label="%s"><b class="n%d">%s</b></button>' % (k, k, len(i), i) for k, i in modes),
        "".join('<button type="button" class="ico" data-l="%d" aria-label="Level %d"><b>%s</b></button>' % (l, l, "⭐" * n) for n, l in ((1, 1), (2, 3), (3, 6)))))
    stage = '<button type="button" class="askq find" id="ask"></button><div id="field"></div>'
    bar = CUR % IC["up"] + '<span class="lv" aria-label="Level">⭐<b id="lv">1</b></span>' + ICB % ("again", "New", IC["again"])
    return game("/play/find/", "Find it", "Find it – a seek and find game for kids: pictures, numbers, letters", "Find every flower, animal, planet, number or letter hidden on the screen. "
                "New every time, slowly harder. ABC, 123 and Telugu letters too. Free, no login.", stage, bar, data, "find", "/english/words/", sh)


GUN = telugu.guninthalu()
GUN_SLUG = ["ka", "ga", "gha", "cha", "chha", "jha", "tta", "dda", "ddha", "ta", "tha", "da", "dha", "na", "pa", "pha", "bha", "ma", "ya", "ra", "va", "sha", "ssa", "sa", "ha", "lla"]


def gun_page(i):
    """గుణింతాలు of one letter: క కా కి కీ … కః (the tracing slate), and a row of the other letters to go to"""
    c, forms = GUN[i]
    h = trace_page("achulu")
    data = {"key": "gun-" + GUN_SLUG[i], "title": c + " గుణింతాలు", "items": forms, "lines": [], "lang": "te"}
    h = re.sub(r"<script>window\.TRACE=.*?;</script>", lambda m: "<script>window.TRACE=%s;</script>" % json.dumps(data, ensure_ascii=False, separators=(",", ":")), h, flags=re.S)
    path = "/telugu/guninthalu/%s/" % GUN_SLUG[i]
    h = h.replace("/telugu/tracing/achulu/", path)
    h = re.sub(r"<title>.*?</title>", "<title>%s గుణింతాలు – %s – Telugu guninthalu tracing – HERO Palaka</title>" % (c, " ".join(f["n"] for f in forms[:5])), h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + "%s గుణింతాలు వేలితో రాయండి: %s. Free Telugu guninthalu game for kids." % (c, " ".join(f["n"] for f in forms)), h)
    row = '<div class="gl">%s</div>' % "".join('<a href="/telugu/guninthalu/%s/"%s>%s</a>' % (GUN_SLUG[j], ' aria-current="page"' if j == i else "", GUN[j][0]) for j in range(len(GUN)))
    h = re.sub(r'<div class="tabs">.*?</div>', lambda m: m.group(0).replace(' aria-current="page"', "") + row, h, count=1, flags=re.S)
    return h



# ───────── one page for every letter (Dec 2026, for search): the letter, its word, how it is written, a button to trace it ─────────
TE_SLUG = ("a aa i ii u uu ru ruu e ee ai o oo au am aha ka kha ga gha nga cha chha ja jha nya tta ttha dda ddha nna ta tha da dha na pa pha ba bha ma ya ra la va sha ssa sa ha lla ksha rra").split()
HI_SLUG = ("a aa i ii u uu ri e ai o au am ah ka kha ga gha nga cha chha ja jha nya tta ttha dda ddha nna ta tha da dha na pa pha ba bha ma ya ra la va sha ssa sa ha ksha tra gya").split()
EMOJI = {n.lower(): e for _g, _i, _k, its in bank.GROUPS for n, e, _c in its if e}


def order_svg(strokes, lines=()):
    """the letter as drawn by us, every stroke in its own colour with its number at the start"""
    cols = ["#E8445A", "#2C8CEB", "#2FB463", "#8E44D9", "#F08C1A", "#13A39A"]
    out = "".join('<path d="M2 %g H98" stroke="%s" stroke-width=".5"%s/>' % (y, "#E7B9C0" if d else "#B9D4E8", ' stroke-dasharray="1.5 1.5"' if d else "") for y, d in lines)
    for k, d in enumerate(strokes):
        m = re.match(r"M([\d.]+)[ ,]([\d.]+)", d)
        out += '<path class="s" pathLength="1" style="--d:%.1fs" d="%s" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % (.3 + k * 1.0, d, cols[k % 6])
        if m:
            x, y = float(m.group(1)), float(m.group(2))
            out += '<g class="n" style="--d:%.1fs"><circle cx="%g" cy="%g" r="4.2" fill="#fff" stroke="%s" stroke-width="1.4"/><text x="%g" y="%g" font-size="5.5" font-weight="800" text-anchor="middle" fill="%s">%d</text></g>' % (.3 + k * 1.0, x, y, cols[k % 6], x, y + 2, cols[k % 6], k + 1)
    return '<svg viewBox="-6 -6 112 112" class="ord" role="img" aria-label="writing order">%s</svg>' % out


LETTER_SETS = [  # set, url base, tracing page, language words, slugs
    ("capital", "/english/letters/", "/english/tracing/capital/", "en", [L.lower() for L in CAPS]),
    ("achulu", "/telugu/letters/", "/telugu/tracing/achulu/", "te", TE_SLUG[:16]),
    ("hallulu", "/telugu/letters/", "/telugu/tracing/hallulu/", "te", TE_SLUG[16:]),
    ("swar", "/hindi/letters/", "/hindi/tracing/swar/", "hi", HI_SLUG[:13]),
    ("vyanjan", "/hindi/letters/", "/hindi/tracing/vyanjan/", "hi", HI_SLUG[13:]),
]


def letter_pages():
    sets = {x[0]: x for x, _b in SETS}
    out, hubs = {}, {}
    for key, base, trace, lang, slugs in LETTER_SETS:
        items, lines = sets[key][4], sets[key][5]
        allk = [y for y in LETTER_SETS if y[1] == base]
        seq = [(sets[y[0]][4][i], y, i) for y in allk for i in range(len(y[4]))]
        for i, it in enumerate(items):
            slug = slugs[i]
            pos = next(j for j, (a, y, k) in enumerate(seq) if y[0] == key and k == i)
            prev, nxt = seq[pos - 1] if pos else None, seq[pos + 1] if pos + 1 < len(seq) else None
            c = it["n"]
            word = it.get("say", "").split(". ", 1)[1] if ". " in it.get("say", "") else ""
            if lang == "en":
                word = WORDS[c.lower()]
                emo = EMOJI.get(word, "")
                h1, title = "%s %s – %s for %s" % (c, c.lower(), c, word.title()), "Letter %s for kids – how to write %s and %s, %s for %s" % (c, c, c.lower(), c, word.title())
                desc = "How to write the letter %s: %d stroke%s, where to start and which way to go. Trace %s with your finger, learn %s for %s, print a worksheet. Free." % (c, len(it["s"]), "s" if len(it["s"]) > 1 else "", c, c, word)
                body = ("<p>%s is letter %d of the English alphabet. Its small letter is <b>%s</b>. <b>%s for %s</b>%s.</p><p>Capital %s is written in %d stroke%s. Start at the number 1 and follow the colours in order: 1, 2, 3. "
                        "Say the sound while your child writes, and let them trace it with a finger before using a pencil.</p>") % (c, i + 1, c.lower(), c, word.title(), " " + emo if emo else "", c, len(it["s"]), "s" if len(it["s"]) > 1 else "")
            elif lang == "te":
                h1 = "%s – %s" % (c, word) if word else c
                title = "%s అక్షరం ఎలా రాయాలి – Telugu letter %s – %s" % (c, c, ("%s అంటే %s" % (c, word)) if word else "pillala kosam")
                desc = "%s అక్షరం రాసే క్రమం: %d గీతలు, ఎక్కడ మొదలుపెట్టాలి. వేలితో రాయండి%s. Free Telugu letters for kids." % (c, len(it["s"]), (", %s – %s" % (c, word)) if word else "")
                body = ("<p><b>%s</b> తెలుగులో %s. %s</p><p>ఈ అక్షరాన్ని %d గీతల్లో రాస్తాం. 1 దగ్గర మొదలుపెట్టి, రంగుల వరుసలో రాయండి. ముందు వేలితో, తర్వాత పెన్సిల్‌తో.</p>"
                        "<p>%s is a Telugu %s. It is written in %d stroke%s: start at 1 and follow the colours.</p>") % (
                    c, "అచ్చు" if key == "achulu" else "హల్లు", ("%s అంటే <b>%s</b>." % (c, word)) if word else "", len(it["s"]), c, "vowel (అచ్చు)" if key == "achulu" else "consonant (హల్లు)", len(it["s"]), "s" if len(it["s"]) > 1 else "")
            else:
                h1 = "%s – %s" % (c, word) if word else c
                title = "%s अक्षर कैसे लिखें – Hindi letter %s%s" % (c, c, (" – %s से %s" % (c, word)) if word else "")
                desc = "%s लिखने का क्रम: %d रेखाएँ – पहले अक्षर, फिर खड़ी पाई, आख़िर में शिरोरेखा। उंगली से लिखें%s. Free Hindi letters for kids." % (c, len(it["s"]), (", %s से %s" % (c, word)) if word else "")
                body = ("<p><b>%s</b> हिंदी का %s है। %s</p><p>इसे %d रेखाओं में लिखते हैं: 1 से शुरू करें और रंगों के क्रम में लिखें। शिरोरेखा सबसे आख़िर में।</p>"
                        "<p>%s is a Hindi %s, written in %d strokes: body first, then the standing line, the head line last.</p>") % (
                    c, "स्वर" if key == "swar" else "व्यंजन", ("%s से <b>%s</b>।" % (c, word)) if word else "", len(it["s"]), c, "vowel (स्वर)" if key == "swar" else "consonant (व्यंजन)", len(it["s"]))
            path = base + slug + "/"
            ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": title, "description": desc, "inLanguage": {"en": "en", "te": "te", "hi": "hi"}[lang],
                  "educationalLevel": "Preschool", "learningResourceType": "Activity", "isAccessibleForFree": True, "url": BASE + path, "audience": {"@type": "EducationalAudience", "educationalRole": "student"}}
            pv = '<a class="ar" href="%s%s/" aria-label="%s">‹</a>' % (prev[1][1], prev[1][4][prev[2]], prev[0]["n"]) if prev else '<span class="ar"></span>'
            nx = '<a class="ar" href="%s%s/" aria-label="%s">›</a>' % (nxt[1][1], nxt[1][4][nxt[2]], nxt[0]["n"]) if nxt else '<span class="ar"></span>'
            emo = EMOJI.get(word, "") if lang == "en" else ""
            chip = '<button type="button" class="wd" data-say="%s">%s<b>%s</b></button>' % (html.escape(it.get("say", c)), ("<span>%s</span>" % emo) if emo else "", html.escape(word.title() if lang == "en" else word)) if word else ""
            b = ('<div class="in lt"><h1 class="sr">%s</h1><div class="lstage">%s<button type="button" class="draw %s" aria-label="%s">%s</button>%s</div>%s'
                 '<a class="go" href="%s#%d" aria-label="Write %s"><svg viewBox="0 0 40 40" aria-hidden="true"><path d="M9 31l2-7 15-15 5 5-15 15z" fill="#fff"/></svg></a>'
                 '<details class="pn"><summary>For parents</summary>%s<p><a href="%s">All letters</a> · <a href="/parents/">Worksheets to print</a></p></details></div>'
                 '<script type="application/ld+json">%s</script><script>document.querySelectorAll(".draw").forEach(function(b){b.onclick=function(){var s=b.querySelector("svg");s.classList.remove("on");void s.offsetWidth;s.classList.add("on")}});'
                 'document.querySelectorAll(".wd").forEach(function(b){b.onclick=function(){window.HPSAY&&window.HPSAY(b.dataset.say)}});document.querySelector(".draw svg").classList.add("on")</script>') % (
                html.escape(title), pv, lang, c, order_svg(it["s"], lines if lang == "en" else ()), nx, chip, trace, i, c, body, base, json.dumps(ld, ensure_ascii=False))
            out[path] = page(path, "kids", title + " – HERO Palaka", desc, b, lang={"en": "en", "te": "te", "hi": "hi"}[lang], pic={"te": "telugu"}.get(lang, "home"))
            hubs.setdefault(base, []).append((path, c, word))
    names = {"/english/letters/": ("ABC – every letter, how to write it", "A to Z: how to write every capital letter, with its word. Tap a letter."),
             "/telugu/letters/": ("తెలుగు అక్షరాలు – అ నుండి ఱ వరకు, ఎలా రాయాలి", "All 52 Telugu letters: how to write each one, stroke by stroke, with a word. అచ్చులు, హల్లులు."),
             "/hindi/letters/": ("हिंदी वर्णमाला – अ से ज्ञ तक, कैसे लिखें", "All 49 Hindi letters: how to write each one, stroke by stroke, with a word. स्वर, व्यंजन.")}
    for base, its in hubs.items():
        t, d = names[base]
        b = '<div class="in txt lt"><h1>%s</h1><p>%s</p><div class="lgrid">%s</div></div>' % (t, d, "".join('<a href="%s"><b>%s</b><small>%s</small></a>' % (p, c, html.escape(w)) for p, c, w in its))
        out[base] = page(base, "kids", t + " – HERO Palaka", d, b)
    return out



GUIDES = [  # path, language, title, description, sections [(heading, paragraphs)], links
    ("/parents/teach-abc/", "en", "How to teach your child to write ABC at home (ages 3 to 6)",
     "A simple, calm way to teach writing at home: lines and curves first, then capital letters, then small letters. Ten minutes a day, with free tracing games and worksheets.",
     [("Start before letters", ["Every letter is made of a few simple moves: a standing line, a sleeping line, a slant, a curve and a circle. "
                                "A child who can draw these moves well finds letters easy. Spend the first week on lines and curves only."]),
      ("Then capital letters", ["Capital letters are made of straight lines and big curves, so they come before small letters. "
                                "Start with the easy ones: L, T, I, H, E, F. Then A, V, W, X, M, N. Curved letters like C, O, S, G come last."]),
       ("Finger first, pencil later", ["Let your child trace the letter with a finger on the screen or in a plate of rice or sand. The finger learns the path. "
                                       "Only then give a thick pencil or crayon and a printed worksheet."]),
       ("Always from the top", ["Most letters start at the top. Say the move out loud while your child writes: “down, down, across”. "
                                "This habit makes later handwriting quick and neat."]),
       ("Short and happy", ["Ten minutes a day is plenty for a three or four year old. Stop while it is still fun. "
                            "Praise the effort, not only a perfect letter."])],
     [("/english/tracing/lines/", "Lines"), ("/english/tracing/curves/", "Curves"), ("/english/tracing/capital/", "ABC tracing"), ("/english/letters/", "Every letter, how to write it"), ("/parents/", "Worksheets")]),
    ("/parents/telugu-letters/", "te", "పిల్లలకు తెలుగు అక్షరాలు ఎలా నేర్పించాలి – How to teach Telugu letters",
     "ఇంట్లో రోజుకు పది నిమిషాలు: అచ్చులు, హల్లులు, గుణింతాలు – ఏ క్రమంలో, ఎలా. Free Telugu tracing games and worksheets for kids.",
     [("ముందు గుండ్రటి గీతలు", ["తెలుగు అక్షరాలు చాలావరకు గుండ్రంగా ఉంటాయి. అందుకే ముందు సున్నాలు, వంపులు, అలలు వేయించండి. "
                               "Telugu letters are round, so circles and curves come first."]),
      ("అచ్చులు, తర్వాత హల్లులు", ["అ ఆ ఇ ఈ తో మొదలుపెట్టండి. ప్రతి అక్షరంతో ఒక పదం చెప్పండి: అ – అమ్మ, ఆ – ఆవు. "
                                  "హల్లుల్లో ఒకే ఆకారం ఉన్నవి కలిపి నేర్పించండి: ద ధ, ప ఫ వ, బ భ."]),
      ("తలకట్టు చివర", ["హల్లు రాసేటప్పుడు ముందు అక్షరం శరీరం, తర్వాత తలకట్టు. ఈ అలవాటు గుణింతాలకు సహాయపడుతుంది. "
                         "Write the body of the letter first and the tick (తలకట్టు) last."]),
      ("గుణింతాలు", ["హల్లులు బాగా వచ్చాక గుణింతాలు: క కా కి కీ. ఒక్కో గుర్తు ఒక్కో రోజు చాలు. "
                     "“ఏది కి?” లాంటి ఆటలు గుర్తులను గుర్తుపట్టడానికి బాగా పనిచేస్తాయి."]),
      ("చిన్నగా, సంతోషంగా", ["రోజుకు పది నిమిషాలు చాలు. బాగా రాసినప్పుడు మెచ్చుకోండి. తప్పు రాస్తే మళ్ళీ చేసి చూపించండి – తిట్టకండి."])],
     [("/telugu/tracing/achulu/", "అ ఆ ఇ"), ("/telugu/tracing/hallulu/", "క ఖ గ"), ("/telugu/guninthalu/ka/", "గుణింతాలు"), ("/telugu/letters/", "ప్రతి అక్షరం ఎలా రాయాలి"), ("/telugu/worksheets/", "Worksheets – 52 letters")]),
    ("/parents/hindi-letters/", "hi", "बच्चों को हिंदी वर्णमाला कैसे सिखाएँ – How to teach Hindi letters",
     "घर पर रोज़ दस मिनट: स्वर, व्यंजन, शिरोरेखा – किस क्रम में और कैसे। Free Hindi tracing games for kids.",
     [("शिरोरेखा सबसे आख़िर में", ["स्कूल में बच्चों को पहले अक्षर का आकार, फिर खड़ी पाई और सबसे आख़िर में ऊपर की रेखा (शिरोरेखा) लिखना सिखाया जाता है। "
                                   "Body first, then the standing line, the head line last."]),
      ("पहले स्वर", ["अ आ इ ई से शुरू करें, हर अक्षर के साथ एक शब्द बोलें: अ – अनार, आ – आम।"]),
      ("एक जैसे व्यंजन साथ में", ["जिन व्यंजनों का आकार मिलता है, उन्हें साथ सिखाएँ: ब व, घ ध, प ष, म भ। इससे फ़र्क़ जल्दी समझ आता है।"]),
      ("थोड़ा और खुशी से", ["रोज़ दस मिनट काफ़ी हैं। पहले उंगली से, फिर पेंसिल से। अच्छा लिखने पर तारीफ़ करें।"])],
     [("/hindi/tracing/swar/", "स्वर अ आ इ"), ("/hindi/tracing/vyanjan/", "व्यंजन क ख ग"), ("/hindi/letters/", "हर अक्षर कैसे लिखें"), ("/play/letter-grid/#hi", "अक्षर खोजें")]),
    ("/parents/screen-time/", "en", "Learning games and screen time for small children",
     "How we keep HERO Palaka gentle for small children – short sessions, no timers, no ads – and simple ways to make screen time count.",
     [("Short and together", ["For children under five, a few short sessions with a grown-up nearby work best. Sit with them, name the pictures, count together."]),
      ("Then off the screen", ["After a tracing game, write the same letter on paper, in sand or with chalk. After a colouring page, colour a printed one. "
                              "The screen shows the way; the hands learn it."]),
      ("How we keep it calm", ["There are no timers, no wrong-answer buzzers and no ads. Nothing to buy, nothing to sign up for. "
                               "Stars are kept on your own device only."])],
     [("/parents/", "Worksheets to print"), ("/privacy/", "Privacy"), ("/", "All games")]),
]


def guide_pages():
    out = {}
    for path, lang, title, desc, secs, links in GUIDES:
        b = '<div class="in txt"><h1>%s</h1>%s<section class="card"><h2>%s</h2><ul>%s</ul></section></div>' % (
            html.escape(title), "".join('<section class="card"><h2>%s</h2>%s</section>' % (html.escape(h), "".join("<p>%s</p>" % html.escape(p) for p in ps)) for h, ps in secs),
            {"en": "Try it", "te": "ఆడండి", "hi": "खेलें"}[lang], "".join('<li><a href="%s">%s</a></li>' % (u, html.escape(t)) for u, t in links))
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": lang, "author": {"@type": "Organization", "name": "HERO Palaka"}, "url": BASE + path}
        out[path] = page(path, "parents", title + " – HERO Palaka", desc, b + '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False), lang=lang)
    return out



CATS = [  # path, section index, page title, description, heading for parents, paragraphs, links
    ("/english/", 0, "English for kids – ABC tracing, first words, colours", "Free English learning games for kids aged 2 to 6: trace ABC and abc with a finger, 500 first words with pictures, colours, word search, letter grid and writing your own name.",
     "English games for young children", ["Children start with lines and curves, then trace capital letters A to Z and small letters a to z with a finger. Each letter shows where to start and which way to go.",
     "Words has more than 500 pictures in 30 groups – animals, birds, fruits, vegetables, flowers, planets, vehicles, clothes, feelings – with a new mix every time. Colours, Word search and Letter grid make the same words into games.",
     "Everything is free, with no ads and no sign-up."], [("/english/letters/", "Every letter A–Z, how to write it"), ("/parents/teach-abc/", "How to teach ABC at home")]),
    ("/numbers/", 1, "Maths for kids – 123 tracing, counting, add, take away, more or less, share", "Free maths games for kids aged 2 to 6: trace 0 to 9, count up to 20, add and take away with pictures, compare more and less, and share fairly – a first step to division. No ads, no sign-up.",
     "Maths games for young children", ["Trace numbers 0 to 9 with a finger, then count real things: touch each one once and pick how many. Shapes and Shadows train the eyes for maths.",
     "No timers and no wrong-answer buzzers – a wrong pick only says “let's count again”."], [("/numbers/tracing/digits/", "Trace 0–9"), ("/numbers/count/", "Count 1–20")]),
    ("/play/", 2, "Learning games for kids – colouring, puzzles, memory, maze, rangoli", "Free learning games for children aged 2 to 6: colouring pages that come alive, jigsaw puzzles, memory, odd one out, patterns, spot the difference, mazes, dot to dot and rangoli.",
     "Play and learn", ["Forty colouring pages drawn by us – animals, flowers, festivals, birds and vehicles – and each one comes alive when it is finished. The same pictures become jigsaw puzzles of 4, 6 or 9 pieces.",
     "Find it, Memory, Odd one out, What comes next, Spot it, Maze, Dots and Rangoli take from a bank of 500 pictures, so nearly every round is new, and each slowly gets harder."], [("/play/find/", "Find it"), ("/play/rangoli/", "Rangoli")]),
    ("/telugu/", 3, "తెలుగు అక్షరాలు – Telugu letters for kids: అ ఆ ఇ, క ఖ గ, గుణింతాలు", "పిల్లల కోసం తెలుగు: అచ్చులు, హల్లులు వేలితో రాయడం, గుణింతాలు, ఆటలు. Free Telugu learning games and worksheets – no ads, no sign-up.",
     "తెలుగు నేర్చుకుందాం", ["అ నుండి అః వరకు 16 అచ్చులు, క నుండి ఱ వరకు 36 హల్లులు – ప్రతి అక్షరం ఎక్కడ మొదలుపెట్టాలో, ఏ వైపు రాయాలో చూపిస్తుంది. తర్వాత 26 అక్షరాలకు గుణింతాలు: క కా కి కీ … కః.",
     "Trace all 52 Telugu letters and the guninthalu with a finger, play “ఏది కి?”, and print worksheets of every letter."], [("/telugu/letters/", "ప్రతి అక్షరం ఎలా రాయాలి"), ("/parents/telugu-letters/", "తెలుగు ఎలా నేర్పించాలి"), ("/telugu/worksheets/", "Worksheets – 52 letters")]),
    ("/hindi/", 4, "हिंदी वर्णमाला – Hindi letters for kids: अ आ इ, क ख ग", "बच्चों के लिए हिंदी: स्वर और व्यंजन उंगली से लिखें, अक्षर खोजें। Free Hindi learning games – no ads, no sign-up.",
     "हिंदी सीखें", ["अ से अः तक 13 स्वर और क से ज्ञ तक 36 व्यंजन – पहले अक्षर, फिर खड़ी पाई, आख़िर में शिरोरेखा, जैसे स्कूल में सिखाते हैं।",
     "Trace the Hindi letters with a finger, find them in the letter grid and in Find it."], [("/hindi/letters/", "हर अक्षर कैसे लिखें"), ("/parents/hindi-letters/", "हिंदी कैसे सिखाएँ")]),
    ("/science/", 6, "Science for kids – grow a plant, living or not, float or sink, weather", "Free first science games for children aged 3 to 6: grow a plant and put life cycles in order, sort living and non-living things, guess what floats or sinks, and dress for the weather. No ads, no sign-up.",
     "First science for young children", ["Children learn science by looking, guessing and trying. Each game asks a simple question, lets the child guess, and shows what really happens.",
     "Grow starts with seed, water and sun, then life cycles: seed to flower, egg to hen, caterpillar to butterfly. Living or not, Float or sink and Weather sort the world into simple groups."], [("/science/grow/", "Grow"), ("/science/float-sink/", "Float or sink")]),
    ("/basics/", 5, "First steps to writing – lines, curves, colours and shapes for kids", "Before letters: standing, sleeping and slanting lines, curves and circles, colours and shapes – free first writing games for children aged 2 to 5. No ads, no sign-up.",
     "Before letters", ["Every letter in every language is made of lines and curves. Children who first trace lines, curves and circles find letters easier.",
     "Colours and shapes train the eyes: naming, finding and sorting."], [("/english/tracing/lines/", "Lines"), ("/english/tracing/curves/", "Curves")]),
]


def cat_pages():
    out = {}
    lang = {"/telugu/": "te", "/hindi/": "hi"}
    for path, k, title, desc, h, ps, links in CATS:
        t, c, d, its = SECTIONS[k]
        b = ('<div class="in"><h1 class="cat" style="--k:%s">%s</h1><section style="--k:%s;--kd:%s"><div class="g">%s</div></section>'
             '<section class="card about"><h2>%s</h2>%s<ul>%s</ul></section></div>') % (
            c, t, c, d, "".join(circle(x) for x in its), html.escape(h), "".join("<p>%s</p>" % html.escape(p) for p in ps), "".join('<li><a href="%s">%s</a></li>' % (u, html.escape(x)) for u, x in links))
        out[path] = page(path, "kids", title + " – HERO Palaka", desc, b, lang=lang.get(path, "en"), pic="telugu" if path == "/telugu/" else "home")
    return out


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


DOTS = [{'n': 'Star', 'e': '⭐', 'c': '#FFD23D', 'p': [[50.0, 10.0], [60.6, 39.4], [91.8, 40.4], [67.1, 59.6], [75.9, 89.6], [50.0, 72.0], [24.1, 89.6], [32.9, 59.6], [8.2, 40.4], [39.4, 39.4]]}, {'n': 'Heart', 'e': '❤️', 'c': '#E8445A', 'p': [[50, 90], [18, 60], [10, 38], [18, 20], [34, 14], [50, 26], [66, 14], [82, 20], [90, 38], [82, 60]]}, {'n': 'House', 'e': '🏠', 'c': '#F79A1E', 'p': [[20, 90], [20, 48], [50, 18], [80, 48], [80, 90]]}, {'n': 'Fish', 'e': '🐟', 'c': '#2C8CEB', 'p': [[8, 50], [28, 30], [58, 28], [76, 42], [94, 26], [94, 74], [76, 58], [58, 72], [28, 70]]}, {'n': 'Kite', 'e': '🪁', 'c': '#8E44D9', 'p': [[50, 6], [82, 44], [50, 94], [18, 44]]}, {'n': 'Sailboat', 'e': '⛵', 'c': '#30C2C8', 'p': [[50, 8], [80, 58], [94, 60], [78, 86], [22, 86], [6, 60], [48, 60]]}, {'n': 'Tree', 'e': '🌲', 'c': '#2FB463', 'p': [[50, 6], [76, 40], [62, 40], [86, 70], [56, 70], [56, 94], [44, 94], [44, 70], [14, 70], [38, 40], [24, 40]]}, {'n': 'Rocket', 'e': '🚀', 'c': '#E8445A', 'p': [[50, 4], [64, 24], [64, 68], [80, 88], [60, 80], [40, 80], [20, 88], [36, 68], [36, 24]]}, {'n': 'Moon', 'e': '🌙', 'c': '#FFD23D', 'p': [[63.7, 12.4], [84.6, 30.0], [89.4, 56.9], [75.7, 80.6], [50.0, 90.0], [24.3, 80.6], [10.6, 56.9], [15.4, 30.0], [36.3, 12.4], [37.8, 35.0], [37.8, 65.0], [62.0, 80.0], [86.2, 65.0], [86.2, 35.0]]}, {'n': 'Ball', 'e': '⚽', 'c': '#2C8CEB', 'p': [[50.0, 8.0], [71.0, 13.6], [86.4, 29.0], [92.0, 50.0], [86.4, 71.0], [71.0, 86.4], [50.0, 92.0], [29.0, 86.4], [13.6, 71.0], [8.0, 50.0], [13.6, 29.0], [29.0, 13.6]]}, {'n': 'Cat', 'e': '🐱', 'c': '#F79A1E', 'p': [[18, 92], [18, 28], [36, 44], [64, 44], [82, 28], [82, 92]]}, {'n': 'Cup', 'e': '☕', 'c': '#8A5733', 'p': [[22, 22], [78, 22], [72, 88], [28, 88]]}, {'n': 'Butterfly', 'e': '🦋', 'c': '#FF6FA5', 'p': [[50, 30], [70, 10], [92, 24], [80, 50], [92, 76], [70, 92], [50, 70], [30, 92], [8, 76], [20, 50], [8, 24], [30, 10]]}, {'n': 'Triangle', 'e': '🔺', 'c': '#2FB463', 'p': [[50, 10], [92, 86], [8, 86]]}, {'n': 'Square', 'e': '🟦', 'c': '#2C8CEB', 'p': [[14, 14], [86, 14], [86, 86], [14, 86]]}, {'n': 'Hexagon', 'e': '⬢', 'c': '#7BAE3F', 'p': [[50.0, 6.0], [88.1, 28.0], [88.1, 72.0], [50.0, 94.0], [11.9, 72.0], [11.9, 28.0]]}, {'n': 'Diamond', 'e': '💎', 'c': '#30C2C8', 'p': [[30, 16], [70, 16], [90, 38], [50, 92], [10, 38]]}, {'n': 'Umbrella', 'e': '☂️', 'c': '#8E44D9', 'p': [[8, 52], [20, 26], [50, 10], [80, 26], [92, 52], [54, 52], [54, 84], [44, 92], [38, 86], [48, 84], [48, 52]]}, {'n': 'Arrow', 'e': '➡️', 'c': '#F79A1E', 'p': [[8, 40], [56, 40], [56, 18], [94, 50], [56, 82], [56, 60], [8, 60]]}, {'n': 'Bell', 'e': '🔔', 'c': '#FFC93C', 'p': [[50, 8], [66, 22], [70, 60], [86, 78], [14, 78], [30, 60], [34, 22]]}]


PLAYS = [  # path, game, title, page title, description, icon for the sheet
    ("/play/memory/", "memory", "Memory", "Memory game for kids – find the pairs", "Turn two cards and find the pairs: animals, fruits, flowers, planets and more. A new set every time. Free, no login."),
    ("/play/odd-one-out/", "odd", "Odd one out", "Odd one out – which one is different?", "Three of a kind and one that is not: find the different one. Hundreds of pictures, new every round. Free, no login."),
    ("/play/what-next/", "next", "What comes next", "What comes next – patterns for kids", "Look at the pattern and pick what comes next. Easy at first, slowly harder. Free, no login."),
    ("/play/shadows/", "shadow", "Shadows", "Shadow match for kids – whose shadow is it?", "Look at the shadow and find the picture that made it. Hundreds of pictures. Free, no login."),
    ("/play/spot/", "spot", "Spot it", "Spot the difference for kids", "Two pictures, a few things changed: find what is different. New every time. Free, no login."),
    ("/play/letter-grid/", "lgrid", "Letter grid", "Letter grid – find every letter: ABC, abc, 123, అ ఆ", "A grid of letters: find every A, every b, every 7 or every అ. Look-alike letters later. Free, no login."),
    ("/english/word-search/", "wsearch", "Word search", "Word search for kids – with pictures", "Short words with their pictures hidden in a grid: slide your finger across the word. For ages 5 and up. Free, no login."),
    ("/telugu/guninthalu/game/", "gun", "ఏది కి?", "తెలుగు గుణింతాలు ఆట – Telugu guninthalu game: which one is కి?", "క + ి = ? Pick the right గుణింతం from three or more. Telugu letters game for kids, new every round. Free, no login."),
    ("/play/dots/", "dots", "Dots", "Dot to dot for kids – join 1 2 3 and see the picture", "Join the dots in order, 1, 2, 3 …, and a picture appears: a star, a fish, a house, a rocket and more. Learn to count while you play. Free, no login."),
    ("/play/rangoli/", "muggu", "Rangoli", "Rangoli for kids – draw a dot rangoli (muggu, kolam) with your finger", "A grid of dots and a rangoli to follow: slide your finger from dot to dot and draw it. A new rangoli every time, bigger as you go. Free, no login."),
    ("/play/maze/", "maze", "Maze", "Maze for kids – help the bunny find the carrot", "Slide your finger to take the little one to its food. A new maze every time, bigger as you go. Free, no login."),
    ("/maths/measure/", "measure", "Measure", "Longer, taller, heavier – measuring for kids", "Which is longer? Which is taller? Which is heavier? Compare pencils, trees and animals – then pick the longest of three. Six levels. Free, no login."),
    ("/maths/groups/", "groups", "Groups", "Groups for kids – a first step to multiplication", "Plates with the same number on each: how many altogether? Pictures first, then 3 × 2 = 6. Six levels. Free, no login."),
    ("/science/animals/", "homes", "Animal homes", "Animal homes and food for kids – where does it live, what does it eat?", "Where does the bird live? What does the monkey eat? Match animals to their homes and their food. Six levels. Free, no login."),
    ("/science/senses/", "senses", "Five senses", "Five senses for kids – eyes, ears, nose, tongue and hands", "Music, a flower, ice cream, a rainbow, a soft teddy: which part of the body do we use? Six levels. Free, no login."),
    ("/science/healthy-food/", "food", "Healthy food", "Healthy food for kids – good every day or only sometimes?", "Sort fruit, vegetables, milk and sweets: what is good for us every day? Six levels. Free, no login."),
    ("/science/magnet/", "magnet", "Magnet", "Magnets for kids – what does a magnet pull?", "A key, a pin, a teddy, a leaf: will the magnet pull it? Six levels. Free, no login."),
    ("/science/grow/", "grow", "Grow", "Grow a plant and life cycles for kids", "Put a seed in the soil, give it water and sun, and watch it grow – then put life cycles in order: seed to flower, egg to hen, caterpillar to butterfly. Six levels. Free, no login."),
    ("/science/living/", "living", "Living or not", "Living and non-living things for kids", "Is it living or not living? Sort animals, birds, flowers, toys and things into two groups. Six levels. Free, no login."),
    ("/science/float-sink/", "float", "Float or sink", "Float or sink for kids – a first science game", "Will it float or sink? Guess, then watch it in the water: a duck, a leaf, a key, a stone and more. Six levels. Free, no login."),
    ("/science/weather/", "weather", "Weather", "Weather for kids – what to wear on a sunny, rainy or cold day", "Sunny, rainy or cold: help Sravani pick what she needs – an umbrella, a cap, a scarf. Six levels. Free, no login."),
    ("/maths/add/", "add", "Add", "Addition for kids – add with pictures, then with numbers", "Two groups of fruit come together: how many altogether? Pictures first, then 2 + 1 = 3, slowly up to 10. Six levels. Free, no login."),
    ("/maths/take-away/", "minus", "Take away", "Subtraction for kids – take away with pictures", "Some fly away, some stay: how many are left? Pictures first, then 5 − 2 = 3, slowly up to 10. Six levels. Free, no login."),
    ("/maths/more-less/", "compare", "More or less", "More or less for kids – compare groups and numbers", "Which side has more? Which has less? Groups of pictures first, then numbers up to 20. Six levels. Free, no login."),
    ("/maths/share/", "share", "Share", "Sharing for kids – a first step to division", "Share the fruit so every child gets the same – then say how many each one gets. Two, three and four friends. Six levels. Free, no login."),
]


TEACH = ("add", "minus", "compare", "share", "measure", "groups", "grow", "living", "float", "weather", "homes", "senses", "food", "magnet")      # games that teach first (owner, 23 Dec 2026)


def play_page(path, kind, title, ptitle, desc, extra=None, lang="en"):
    data = {"key": kind, "game": kind}
    if kind == "gun":
        data["cons"] = [c for c, _f in GUN]
        data["signs"] = telugu.SIGNS
    if kind == "dots":
        data["pics"] = DOTS
    if kind not in ("lgrid", "maze", "gun", "dots", "muggu") and not extra:
        data["groups"] = bank_sets()
    if kind in ("grow", "float", "weather", "homes", "senses", "food", "magnet"):
        data["sci"] = sci.data()
    data.update(extra or {})
    if kind == "lgrid":
        data["te"] = [x["n"] for x in telugu.ACHULU + telugu.HALLULU if len(x["n"]) == 1]
        data["hi"] = [x["n"] for x in hindi.SWAR + hindi.VYANJAN if len(x["n"]) == 1]
        data["modes"] = [["cap", "ABC"], ["small", "abc"], ["num", "123"], ["te", "అ"], ["hi", "अ"]] + [[L[0], (L[8] or L[9]).split()[0]] for L in LANGS_ON]
        data["more"] = {L[0]: [c for c in (L[8] + " " + L[9]).split() if len(c) == 1] for L in LANGS_ON}
    modes = "".join('<button type="button" class="ico" data-m="%s" aria-label="%s"><b class="n%d">%s</b></button>' % (k, i, len(i), i) for k, i in data.get("modes", []))
    sh = '<div class="sh" id="pick" hidden>%s<div class="tabs lvls">%s</div></div>' % ('<div class="tabs big">%s</div>' % modes if modes else "",
        "".join('<button type="button" class="ico" data-l="%d" aria-label="Level %d"><b>%s</b></button>' % (l, l, "⭐" * l if l <= 3 else "🌟" * (l - 3)) for l in (1, 2, 3, 4, 5, 6)))
    nxt = dict((k, p) for p, k, *_r in PLAYS)
    order = [k for _p, k, *_r in PLAYS]
    learn = ICB % ("learn", "Learn again", '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/></svg>') if kind in TEACH else ""
    return game(path, title, ptitle, desc, '<button type="button" class="askq find" id="ask" hidden></button><div id="pb"></div>',
                learn + CUR % IC["up"] + ICB % ("again", "New", IC["again"]), data, "play", nxt[order[(order.index(kind) + 1) % len(order)]], sh, lang=lang)


HI_AK = re.compile("(?:[\u0915-\u0939\u0958-\u095F]\u093C?\u094D)*[\u0915-\u0939\u0958-\u095F]\u093C?[\u093E-\u094C]?[\u0900-\u0903]?|[\u0904-\u0914][\u0900-\u0903]?")


def hi_word_sets():
    """Hindi first words (langs.HI_GROUPS) with the bank's pictures, and how to say each in English letters"""
    by = {}
    for _n, _i, _k, its in bank.GROUPS:
        for w, e, _c in its:
            by.setdefault(w, e or PICS.get(w, ""))
    return [{"n": hn, "i": ic, "k": k, "w": [{"n": h, "p": by[en], "ph": ph} for en, h, ph in ws if by.get(en)]} for hn, _en, ic, k, ws in langs.HI_GROUPS]


def hi_words_page():
    sets = hi_word_sets()
    data = {"key": "hiwords", "ask": "", "ask2": " कहाँ है?", "sets": sets}
    sh = '<div class="sh" id="pick" hidden><div class="tabs big wrap">%s</div></div>' % "".join('<button type="button" class="ico" data-i="%d" data-k="%s" aria-label="%s">%s</button>' % (i, x["k"], x["n"], x["i"]) for i, x in enumerate(sets))
    return game("/hindi/words/", "शब्द", "हिंदी शब्द – Hindi words for kids with pictures and pronunciation", "पहले हिंदी शब्द: जानवर, फल, सब्ज़ियाँ, घर – चित्र छूकर नाम सुनें, फिर ढूँढें। Hindi first words with pictures and how to say them. Free, no login.",
                '<button type="button" class="askq" id="ask" hidden></button><div id="pics"></div>',
                CUR % IC["up"] + ICB % ("m-see", "Look", IC["eye"]) + ICB % ("m-find", "Find", IC["ask"]) + ICB % ("again", "Again", IC["again"]), data, "words", "/hindi/word-search/", sh, lang="hi")


def hi_ws_page():
    hw = []
    for g in hi_word_sets():
        for w in g["w"]:
            c = HI_AK.findall(w["n"])
            if " " not in w["n"] and "".join(c) == w["n"] and not w["p"].startswith("<") and w["n"] not in [x["n"] for x in hw]:
                hw.append({"n": w["n"], "p": w["p"], "c": c})
    fill = [x["n"] for x in hindi.SWAR + hindi.VYANJAN if len(x["n"]) == 1 and x["n"] not in "ङञ"]
    return play_page("/hindi/word-search/", "wsearch", "शब्द खोज", "हिंदी शब्द खोज – Hindi word search for kids with pictures",
                     "चित्र देखें और शब्द ढूँढें: पहले अक्षर से आख़िरी अक्षर तक उंगली सरकाएँ। Hindi word search with pictures for children. Free, no login.",
                     extra={"key": "hiws", "hw": hw, "fill": fill}, lang="hi")


RTL = ("ur", "ks", "sd")      # written right to left


def lang_parts(L):
    """a language's tracing sets: vowels, consonants and small words (Urdu: all its letters, and small words)"""
    vow, con, words = L[8].split(), L[9].split(), L[10]
    sets = [("vowels", vow), ("consonants", con)] if vow else [("letters", con)]
    return [(k, " ".join(x[:2]), [{"t": c} for c in x]) for k, x in sets] + [("words", words[0][1] + " " + words[0][0], [{"t": w, "p": e} for w, e in words])]


def free_page(L, part):
    """free tracing for the other languages (langs.py): the letter in the phone's font, the child paints over it"""
    code, slug, native, en, _c, _d, tag, font, vow, con, words = L
    parts = lang_parts(L)
    k = [x[0] for x in parts].index(part)
    _p, label, items = parts[k]
    nxt = "/%s/tracing/%s/" % (slug, parts[k + 1][0]) if k + 1 < len(parts) else "/play/letter-grid/#" + code
    data = {"key": "%s-%s" % (code, part[0]), "lang": tag, "font": font, "items": items}
    if tag in RTL:
        data["dir"] = "rtl"
    sh = '<div class="sh" id="pick" hidden><div class="ltr"></div></div>'
    bar = ICB % ("prev", "Back", IC["prev"]) + CUR % IC["up"] + ICB % ("next", "Next", IC["next"]) + ICB % ("again", "Again", IC["again"])
    what = {"vowels": "vowels", "consonants": "consonants", "letters": "letters", "words": "small words"}[part]
    return game("/%s/tracing/%s/" % (slug, part), "%s – %s" % (native, label), "%s %s tracing for kids – %s" % (en, what, label),
                "Trace the %s %s with a finger: big, light letters to paint over, for children aged 3 to 6. Free, no ads, no login." % (en, what),
                '<canvas id="free" aria-label="Trace with your finger"></canvas>', bar, data, "free", nxt, sh, lang=tag)


def lang_pages():
    out = {}
    for L in LANGS_ON:
        code, slug, native, en, c, d, tag, font, vow, con, words = L
        its = [(x[2][0].get("p") or x[2][0]["t"], x[1] if k != "words" else words[0][0], "/%s/tracing/%s/" % (slug, k), "%s-%s" % (code, k[0]), len(x[2]), "") for x in lang_parts(L) for k in [x[0]]]
        its.append(("🔠", (vow or con).split()[0] + " grid", "/play/letter-grid/#" + code, "", 0, ""))
        b = ('<div class="in" lang="%s"%s><h1 class="cat" style="--k:%s">%s</h1><section style="--k:%s;--kd:%s"><div class="g">%s</div></section>'
             '<section class="card about" lang="en" dir="ltr"><h2>%s for kids</h2><p>Trace the %s letters and a few small words with a finger, then find the letters in the letter grid. '
             'The letters come from your phone&#39;s own font: big and light, and your child paints over them.</p><p>If a letter or word looks wrong, please tell us – we will fix it.</p>'
             '<ul><li><a href="/languages/">All languages</a></li></ul></section></div>') % (tag, ' dir="rtl"' if tag in RTL else "", c, native, c, d, "".join(circle(x) for x in its), en, en)
        out["/%s/" % slug] = page("/%s/" % slug, "kids", "%s letters for kids – %s letters and small words – HERO Palaka" % (en, native),
                                  "Free %s letter tracing for children: letters and small words, traced with a finger. No ads, no sign-up." % en, b, lang=tag)
        for part in [x[0] for x in lang_parts(L)]:
            out["/%s/tracing/%s/" % (slug, part)] = free_page(L, part)
    return out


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
        return game("/play/colouring/", "Colouring", "Colouring for kids – animals, flowers, space", "Colouring pages for young children: pick a colour, tap a part of the animal. 40 pictures drawn by us, and each one comes alive when it is finished. Free, no login.", '<div id="art"></div><div id="pal"></div>', bar, data, "colouring", "/play/puzzle/", sh)
    return game("/play/puzzle/", "Puzzle", "Animal puzzles for kids – 4, 6 and 9 pieces", "Simple jigsaw puzzles for young children: 40 pictures in 4, 6 or 9 big pieces. Free, no login.", '<div id="board"></div>', bar, data, "puzzle", "/play/colouring/", sh)


def parents():
    sets = [{"key": x[0], "items": [{a: it[a] for a in ("n", "s", "c", "svg", "lines") if a in it} for it in x[4]], "lines": [list(y) for y in x[5]]} for x, _b in SETS]
    b = """<div class="in txt"><h1>Parents</h1>
<section class="card"><h2>Worksheets</h2><p>Pick a letter to print it. A4, twelve times.</p><div class="tabs" id="wtabs">{tabs}</div><div class="ltr" id="wl"></div><a class="dl" href="/telugu/worksheets/"><b>తెలుగు – all 52 letters</b><span>PDF, 9 pages</span></a></section>
<section class="card"><h2>Guides</h2><ul><li><a href="/parents/teach-abc/">How to teach ABC at home</a></li><li><a href="/parents/telugu-letters/">తెలుగు అక్షరాలు ఎలా నేర్పించాలి</a></li><li><a href="/parents/hindi-letters/">हिंदी वर्णमाला कैसे सिखाएँ</a></li><li><a href="/parents/screen-time/">Learning games and screen time</a></li></ul><p><a href="/english/letters/">A–Z</a> · <a href="/telugu/letters/">తెలుగు అక్షరాలు</a> · <a href="/hindi/letters/">हिंदी वर्णमाला</a></p></section>
<section class="card"><h2>Free for kids, forever</h2>{give}</section>
<section class="card" id="getapp" hidden><h2>📲 HERO Palaka as an app</h2><p>Puts our icon on your home screen. Games your child has already played also open without internet.</p><button type="button" class="pb ib" hidden>Install</button>
<div class="ih"><p class="ios" hidden>In Safari: tap Share, then “Add to Home Screen”.</p><p class="oth" hidden>In Chrome: tap the ⋮ menu, then “Install app” or “Add to Home screen”.</p></div></section>
<section class="card"><h2>Tell a friend</h2><p>Send this site to a family with small children.</p>{share}</section>
<section class="card" id="ridel" hidden><h2>🚗 Learned in Palaka Ride</h2><div class="rl"></div><p class="small">Kept on this device only.</p></section>
<script>(function(){{var S={{}};try{{S=JSON.parse(localStorage.getItem('hp-ride4')||'{{}}')}}catch(e){{}}var L=S.learned||{{}},k=Object.keys(L).filter(function(x){{return L[x].length}});if(!k.length)return;
var N=RIDENAMES;var c=document.getElementById('ridel');c.hidden=false;c.querySelector('.rl').innerHTML=k.map(function(x){{return '<p><b>'+(N[x]||x)+'</b> · '+L[x].join(' ✅ · ')+' ✅</p>'}}).join('')}})();</script>
<section class="card" id="myprog"><h2>Your child's stars</h2><div class="plist"></div><button type="button" class="pb" id="pclear">Clear the stars</button></section>
<section class="card"><h2>Good to know</h2><ul><li>No ads, no login, no sign-up, no payment.</li><li>No timers. A wrong answer only gets "let's count again".</li><li>Settings open after a small sum for parents. There you can also lock the YouTube button.</li><li>Stars are kept on this device only.</li></ul></section>
<section class="card"><h2>How we teach writing</h2>{how}<details><summary>Where this comes from</summary><ul>{src}</ul></details></section>
<section class="card"><h2>About us</h2><p>HERO Palaka began at home: a family making things for their own little one to learn with joy. Sravani is a curious little girl, and Hero is her talking slate.</p></section>
<p class="ft"><a href="/privacy/">Privacy</a></p></div><div id="sheet" aria-hidden="true"></div>
<script>window.SETS={data};</script><script src="{js}" defer></script>""".format(
        give=give(), share=share_row(), tabs="".join('<button type="button" class="ico" data-i="%d" aria-label="%s">%s</button>' % (i, x[2], icon(SETIC[x[0]])) for i, (x, _b) in enumerate(SETS)),
        how="".join("<details><summary>%s</summary><p>%s</p></details>" % (x[2], GROWN[x[0]]) for x, _b in SETS),
        src="".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (u, t) for t, u in SOURCES), data=json.dumps(sets, ensure_ascii=False, separators=(",", ":")), js=ver("print.js")).replace("RIDENAMES", json.dumps({x["code"]: x["en"] for x in ride_langs()}))
    return page("/parents/", "parents", "For parents – HERO Palaka", "Printable tracing worksheets, your child's stars, and how HERO Palaka teaches writing.", b)


def search():
    b = """<div class="in"><h1 class="sr">Search</h1><input id="q" type="search" placeholder="ABC" autocomplete="off" aria-label="Search"><div class="g" id="res">%s</div></div>
<script>(function(){var q=document.getElementById('q'),a=[].slice.call(document.querySelectorAll('#res .it'));q.oninput=function(){var v=q.value.trim().toLowerCase();a.forEach(function(x){x.hidden=!!v&&x.dataset.w.indexOf(v)<0})}})();</script>""" % "".join(
        circle(x).replace('class="it', 'style="--k:%s" data-w="%s" class="it' % (c, html.escape((x[1] + " " + t + " " + x[5]).lower())), 1) for soon in (0, 1) for t, c, _d, its in SECTIONS for x in its if bool(x[2]) != bool(soon))
    return page("/search/", "find", "Search – HERO Palaka", "Search HERO Palaka games.", b)


OWN = ("<p>To know which games children like and how long they play, our own small counter adds up visits. When a page opens and closes it sends only: which page, "
       "how many seconds, whether the visit came from Google, YouTube or a shared link, and whether it is a phone, tablet or computer. No cookies, no name, no IP address and "
       "nothing that can recognise your child; we see only daily totals. Nothing goes to any advertiser.</p>")
GAP = ("<p>To know how many families use HERO Palaka and which games they like, we count visits with Google Analytics – without cookies, without storing anything on your device "
       "to recognise you, and with nothing shared for advertising. We see only totals: pages, country or state, phone or computer, and where visitors came from.</p>")


def privacy():
    b = """<div class="in txt"><h1>Privacy</h1><section class="card"><p>There are no ads, no login, no sign-up and no account on this website; we do not ask your child for any personal information.</p>
<p>The games run in your browser on your device.</p><p>The YouTube button opens our channel on YouTube; YouTube's own policies apply there. Parents can lock the button in the settings.</p>
%s<p>If anything here changes, this page will say so.</p></section></div>""" % (OWN if STATS_URL else GAP)
    return page("/privacy/", "parents", "Privacy – HERO Palaka", "HERO Palaka privacy.", b)


def moved(to):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>HERO Palaka</title><link rel="canonical" href="%s%s"><meta http-equiv="refresh" content="0;url=%s"></head><body><a href="%s">HERO Palaka</a></body></html>\n' % (BASE, to, to, to)


# ───────── our own voice (owner, 22 Dec 2026): every sentence the site says, as (language, text) – voice.yml makes one small sound file for each ─────────
VOICE_OK = {"ta": "ta-IN", "kn": "kn-IN", "ml": "ml-IN", "mr": "mr-IN", "bn": "bn-IN", "gu": "gu-IN", "pa": "pa-IN", "ur": "ur-IN"}      # Google has a good voice for these


def voice_parts(t):
    """the same cut into parts as site.js PARTS: sentence by sentence; the key has no full stop or ! at the end, the spoken text keeps it (so "Wow!" sounds like wow)"""
    return [(re.sub("[!.\u0964]+$", "", p.strip()).strip(), p.strip()) for p in re.findall("[^!?.\u0964]+[!?.\u0964]*\\s*", t) if re.sub("[!.\u0964]+$", "", p.strip()).strip()]


def voice_list():
    say = {}

    def add(lang, t, lively=False):
        for k, said in voice_parts(t):
            if lively or (lang, k) not in say:
                say[(lang, k)] = said if lively else k
    for x, _b in SETS:
        lang = {"achulu": "te-IN", "hallulu": "te-IN", "swar": "hi-IN", "vyanjan": "hi-IN"}.get(x[0], "en-IN")
        for it in x[4]:
            add(lang, it.get("say", ""))
    for t in sci.lines():
        add("en-IN", t, True)
    pj = open(os.path.join(HERE, "assets", "play.js"), encoding="utf-8").read()      # the lessons' words, as play.js has them
    for line in re.findall(r"say: '((?:[^'\\]|\\')+)'", pj[pj.index("const LESSONS = {"):pj.index("const GAMES = {")]):
        add("en-IN", line.replace("\\'", "'"), True)
    NW = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
    for t in ("Living things eat.", "Living things drink water and grow. A plant is living. A dog is living. We are living too!", "A teddy cannot eat. It cannot grow. A teddy is not living.",
              "A car and a stone are not living.", "Living things go here. Not living things go here. Let us play!", "Two mangoes. One, two.", "One more comes!",
              "Now we count them all. One, two, three!", "Two and one make three. That is adding! Let us play!",
              "It eats, breathes and grows.", "It drinks water and grows.", "It eats and grows.", "It is living!", "It cannot eat or grow.", "It is not living."):
        add("en-IN", t, True)
    for n in range(1, 21):
        add("en-IN", NW[n].capitalize() + "!", True)
    for a_ in range(1, 10):
        for b_ in range(1, 10 - a_ + 1):
            add("en-IN", "%s and %s make %s!" % (NW[a_].capitalize(), NW[b_], NW[a_ + b_]), True)
    for _g, _i, k_, its in bank.GROUPS:
        if k_ in ("animals", "birds", "sea", "bugs", "flowers", "wild", "toys", "travel", "school", "tools", "kitchen", "clothes"):
            for w, _e, _c in its:
                add("en-IN", w.lower().capitalize())
    for t in ("Where does it live?", "What does it eat?", "Which part of the body do we use?", "Is it good for us every day?", "Will the magnet pull it?", "Which one is heavier?", "Which one is lighter?",
              "Which one is taller?", "Which one is shorter?", "Which one is longer?", "Which one is the longest?", "Which one is the shortest?"):
        add("en-IN", t, True)
    for t in ("Is it living or not living?", "Will it float or sink?", "Put the seed in the soil", "Give it water", "Now the sun", "Put them in order. What comes first?",
              "It is sunny. What does Sravani need?", "It is raining. What does Sravani need?", "It is cold. What does Sravani need?"):
        add("en-IN", t, True)
    for t in ("How many altogether?", "How many are left?", "Which has more?", "Which has less?", "Share them. Everyone gets the same.", "How many does each one get?", "Draw the rangoli. Go from dot to dot.", "What a lovely rangoli"):
        add("en-IN", t, True)
    for t in ("Find the words. Slide your finger from the first letter to the last.", "Let's count again"):
        add("en-IN", t)
    sv = open(os.path.join(HERE, "assets", "site.js"), encoding="utf-8").read()      # Sravani's words, as site.js has them (SV), said with their "!"
    for line in re.findall(r"'((?:[^'\\]|\\')+)'", sv[sv.index("const SV = "):sv.index("const bag = ")]):
        add("en-IN", line.replace("\\'", "'"), True)
    for _g, _i, _k, its in bank.GROUPS:
        for w, _e, _c in its:
            add("en-IN", w)
            add("en-IN", ("Where are the %s?" if w.endswith("s") else "Where is the %s?") % w.lower())
            add("en-IN", "Find every " + w.lower())
    for n, _c, _t in COLOURS:
        add("en-IN", n)
        add("en-IN", "Find " + n.lower())
        add("en-IN", "Put it in the %s bucket" % n.lower())
    for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        add("en-IN", "Find every letter " + c)
        add("en-IN", "Find every small " + c.lower())
    for d in "0123456789":
        add("en-IN", "Find every number " + d)
    for t in RIDE_PROMPTS + SKATE_PROMPTS + BALL_PROMPTS + [L["en"] for L in ride_langs()]:
        add("en-IN", t, True)
    for n in range(2, 11):
        add("en-IN", RIDE_NUM[n] + " birds!", True)
    for k in range(1, 10):
        add("en-IN", RIDE_NUM[k] + (" bird flies away!" if k == 1 else " birds fly away!"), True)
        for y in range(1, 10):
            add("en-IN", "%s and %s" % (RIDE_NUM[k], RIDE_NUM[y].lower()))
    for n in range(0, 21):
        add("en-IN", str(n))
    try:      # lines for our videos (voice/extra.json), said with their "!"
        with open(os.path.join(HERE, "voice", "extra.json"), encoding="utf-8") as fh:
            for lang, lines in json.load(fh).items():
                if not lang.startswith("_"):
                    for t in lines:
                        add(lang, t, True)
    except (OSError, ValueError):
        pass
    for g in hi_word_sets():
        add("hi-IN", g["n"])
        for w in g["w"]:
            add("hi-IN", w["n"])
            add("hi-IN", w["n"] + " कहाँ है?")
    for L in LANGS_ON:
        if L[0] in VOICE_OK:
            for _k, _l, items in lang_parts(L):
                for it in items:
                    add(VOICE_OK[L[0]], it["t"])
    return sorted([l, k, said] if said != k else [l, k] for (l, k), said in say.items())


# ───────── Palaka Ride (owner, 22 Dec 2026): Palaka is the car, Sravani drives; a level map, one idea per level, every language ─────────
RIDE_SHAPES = [("Circle", "M50 12A38 38 0 1 0 50 88A38 38 0 1 0 50 12Z", "#E8445A"), ("Square", "M16 16H84V84H16Z", "#2C8CEB"), ("Triangle", "M50 10L90 86H10Z", "#2FB463"),
               ("Star", "M50 8L61 38H93L67 57L77 89L50 70L23 89L33 57L7 38H39Z", "#FFC107"), ("Heart", "M50 86C14 62 6 40 18 24C30 10 46 16 50 30C54 16 70 10 82 24C94 40 86 62 50 86Z", "#E0457B"),
               ("Diamond", "M50 8L88 50L50 92L12 50Z", "#8E44D9")]
RIDE_PATHS = ["M20 60H180", "M20 70Q100 20 180 70", "M20 60Q60 20 100 60T180 60", "M20 70L60 30L100 70L140 30L180 70", "M20 60Q45 25 70 60T120 60T170 60", "M20 75C60 0 140 0 180 75"]
RIDE_STICKERS = "🦁🐘🐒🦒🦓🐼🐨🐯🦊🐰🐸🐢🦋🐞🐝🦜🦚🦉🐬🐳🐙🦀🌻🌸🌈⭐🌙☀️🚀🛸🍎🥭🍌🍓🍉🎈🎁🏆👑🧸🪁🎨🚂🚲⛵🍦🎂🍭🐣🦄"
RIDE_PROMPTS = ["Pick your language!", "Let's ride!", "Find", "How many birds?", "How many are left?", "How many?", "Tap", "Which shape fits?", "What comes next?", "Tap the numbers in order!",
                "Tap the letters in order!", "Which letter does it start with?", "Trace the line to build the bridge!", "We made it!", "You got a sticker!", "Yay! We made it!", "Press the horn!", "Red light! Stop!", "Green light! Go!", "Oops! Red means stop!",
                "What shall we play?", "English", "Numbers", "Telugu", "Hindi", "Colours", "Let's go!", "Collect", "Collect the letters in order!", "Collect the numbers in order!", "Which number is missing?", "What comes before?",
                "Which is the biggest?", "Which is the smallest?", "Which one is different?", "Find the same!", "A train! Stop!", "Stop and pick me up!", "Thank you!", "Go fast and jump!", "Let's race!", "You win!", "So close!", "Car wash!", "So big!", "Goal!", "You got a surprise!"]
RIDE_PROMPTS += [n for n, _p, _c in RIDE_SHAPES]
RIDE_NUM = "Zero One Two Three Four Five Six Seven Eight Nine Ten".split()
_T = RIDE_NUM + "Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen".split()
RIDE_PROMPTS += [_T[n] if n < 20 else ["Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"][n // 10 - 2] + (" " + _T[n % 10].lower() if n % 10 else "") for n in range(1, 100)] + ["One hundred"]      # the numbers of the ride, to 100
RIDE_PROMPTS += ["%s and %s" % (_T[a], _T[c].lower()) for a in range(1, 19) for c in range(1, 10) if a + c <= 20]


def ride_langs():
    def firsts(words, letters):
        return [[w, e, w[0]] for w, e in words if e and not e.startswith("<") and w[0] in letters]
    caps = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    out = [{"code": "en", "tag": "en", "name": "English", "en": "English", "first": "A", "c": "#4FA3D9", "letters": caps, "voice": "en-IN",
            "words": [[w.title(), EMOJI[w], w[0].upper()] for w in WORDS.values() if w in EMOJI]},
           {"code": "te", "tag": "te", "name": "తెలుగు", "en": "Telugu", "first": "అ", "c": "#F0A030", "letters": [x["n"] for x in telugu.ACHULU + telugu.HALLULU], "voice": "te-IN", "words": []}]
    hl = [x["n"] for x in hindi.SWAR + hindi.VYANJAN]
    out.append({"code": "hi", "tag": "hi", "name": "हिंदी", "en": "Hindi", "first": "अ", "c": "#E0457B", "letters": hl, "voice": "hi-IN",
                "words": firsts([(w["n"], w["p"]) for g in hi_word_sets() for w in g["w"] if " " not in w["n"]], hl)})
    for L in LANGS_ON:
        letters = (L[8] + " " + L[9]).split()
        out.append({"code": L[0], "tag": L[6], "name": L[2], "en": L[3], "first": letters[0], "c": L[4], "letters": letters, "voice": VOICE_OK.get(L[0]), "words": firsts(L[10], letters)})
    return out


def ride_page():
    data = {"langs": [{k: x[k] for k in ("code", "tag", "name", "en", "letters", "voice", "words")} for x in ride_langs()], "colours": [[n, c] for n, c, _t in COLOURS if n not in ("White", "Black")], "shapes": RIDE_SHAPES}
    b = '<link rel="stylesheet" href="%s"><h1 class="sr">Palaka Ride</h1><div class="r2" id="r2"></div><script>window.RIDE=%s;</script><script src="%s" defer></script>' % (
        ver("ride.css"), json.dumps(data, ensure_ascii=False, separators=(",", ":")), ver("ride.js"))
    return page("/play/ride/", "kids", "Palaka Ride – a car game for kids to learn ABC, 123, తెలుగు and हिंदी – HERO Palaka",
                "Drive the Palaka car with Sravani on bends, hills and jumps: drive into the right letter, stop at the red light, race, count and spell. 60 levels from easy to hard in English, Telugu and Hindi. Free, no ads, no login.",
                b, True)


def skate_page():
    """Number Skate (the owner's idea, 25 Dec 2026). Until he has played it and said yes: not in the sitemap, not for search engines, no icon on the first page."""
    t = page("/maths/number-skate/", "kids", "Number Skate – a skating number game for kids: count, add, bigger and smaller – HERO Palaka",
             "Pick a number from 1 to 20 and skate: catch the smaller numbers and grow, jump the minus holes, make ten and beat the giant. 60 levels from easy to hard. Free, no ads, no login.",
             '<link rel="stylesheet" href="%s"><link rel="stylesheet" href="%s"><h1 class="sr">Number Skate</h1><div class="r2 sk" id="r2"></div><script src="%s" defer></script>' % (ver("ride.css"), ver("skate.css"), ver("skate.js")), True)
    return t.replace("<title>", '<meta name="robots" content="noindex"><title>', 1)


def ball_page():
    """Ball Badshah (the owner's own series, 25 Dec 2026). He has played it: on the first page since that evening."""
    return page("/play/ball-badshah/", "kids", "Ball Badshah – bowling, cricket and basketball game for kids – HERO Palaka",
             "Help Ball win seven jewels: roll and knock down the pins, bat the balloons for a six, jump off the spring into the basket. Counting, colours and sums on the way. Free, no ads, no login.",
             '<link rel="stylesheet" href="%s"><link rel="stylesheet" href="%s"><h1 class="sr">Ball Badshah</h1><div class="r2 bb" id="r2"></div><script src="%s" defer></script>' % (ver("ride.css"), ver("ball.css"), ver("ball.js")), True)


BALL_PROMPTS = ["Bowling", "Cricket", "Basketball", "Roll the ball!", "Knock down all the pins!", "Jump on the spring!", "Super big ball!", "pins down!", "Strike!", "Tap to hit the balloon!", "Hit the balloons!", "Hit the golden balloon!", "runs!", "Two!", "Four!", "Six!", "Pull the ball and let go!", "Pop the balloons!", "Into the basket!", "You won a jewel!", "Ball is the Baadshah!", "Red!", "Blue!", "Green!", "Yellow!", "Purple!", "Orange!"]
FUNS = [  # just for fun (owner, 25 Dec 2026): path, game, title, page title, description. Hidden until he has played them
    ("/play/balloon-pop/", "pop", "Balloon Pop", "Balloon Pop – a popping game for toddlers and kids", "Tap the balloons and pop them: surprises, water balloons, rainbow balloons and a giant one at the end. For ages 2 and up. Free, no ads, no login."),
    ("/play/peek-a-frog/", "frogs", "Peek-a-Frog", "Peek-a-Frog – tap the frogs, a hide and seek game for kids", "Frogs peek out of their holes: tap them and they jump into the pond. Gold frogs, sleepy frogs, frogs with hats and the frog king. For ages 2 and up. Free, no ads, no login."),
    ("/play/animal-band/", "band", "Animal Band", "Animal Band – a music game for kids: eight singing animals", "Tap the cow, the dog, the cat and the chick and make music. Drums, five songs to follow, and record your own song. For ages 2 and up. Free, no ads, no login.")]


def fun_page(path, g, name, title, desc):
    t = page(path, "kids", title + " – HERO Palaka", desc, '<link rel="stylesheet" href="%s"><link rel="stylesheet" href="%s"><h1 class="sr">%s</h1><div class="r2 fn" id="r2" data-g="%s"></div><script src="%s" defer></script>' % (ver("ride.css"), ver("fun.css"), name, g, ver("fun.js")), True)
    return t.replace("<title>", '<meta name="robots" content="noindex"><title>', 1)


SKATE_PROMPTS = ["Pick your number!", "Let's skate!", "Catch the smaller numbers!", "Get bigger!", "Jump!", "Jump and duck!", "Do a trick!", "Make", "A hungry monster!", "Double!", "Break the giant!", "is bigger than", "Too big!", "Take away", "Slide on the rail!", "Jump high!"]


def app_files():
    """the site as an app (24 Dec 2026): the manifest and the worker that keeps played pages for days without internet"""
    man = {"id": "/", "name": "HERO Palaka", "short_name": "HERO Palaka", "description": "Free Telugu, ABC and number games for kids", "start_url": "/", "scope": "/", "display": "standalone",
           "background_color": "#FFF6DC", "theme_color": "#FFF6DC", "lang": "en", "categories": ["education", "kids"],
           "icons": [{"src": "/assets/app/icon-%d.png" % s, "sizes": "%dx%d" % (s, s), "type": "image/png"} for s in (192, 512)] +
                    [{"src": "/assets/app/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    with open(os.path.join(HERE, "manifest.webmanifest"), "w", encoding="utf-8") as fh:
        json.dump(man, fh, ensure_ascii=False, indent=1)
    first = ["/", ver("site.css"), ver("site.js"), ver("lines.js"), "/assets/img/logo-mark-96.webp", "/favicon.png"]
    with open(os.path.join(HERE, "sw.src.js"), encoding="utf-8") as fh:
        t = fh.read()
    with open(os.path.join(HERE, "sw.js"), "w", encoding="utf-8") as fh:
        fh.write(t.replace("/*FIRST*/[]", json.dumps(first)))


def main():
    pages = {"/": home(), "/parents/": parents(), "/search/": search(), "/privacy/": privacy(), "/telugu/worksheets/": telugu_sheets(), "/numbers/count/": count_page(),
             "/english/words/": words_page(), "/english/colours/": colours_page(), "/play/colouring/": picture_page("colouring"), "/play/find/": find_page(), "/english/my-name/": name_page(),
             **{"/telugu/guninthalu/%s/" % GUN_SLUG[i]: gun_page(i) for i in range(len(GUN))}, **letter_pages(), **guide_pages(), **cat_pages(),
             **{p: play_page(p, k, t, pt, d) for p, k, t, pt, d in PLAYS}, "/play/puzzle/": picture_page("puzzle"),
             "/hindi/words/": hi_words_page(), "/hindi/word-search/": hi_ws_page(), "/play/ride/": ride_page(), "/play/ball-badshah/": ball_page(), **lang_pages()}
    pages.update({bs + x[0] + "/": trace_page(x[0]) for x, bs in SETS})
    old = {"/stories/": "/", "/schools/": "/", "/about/": "/parents/"}      # pages that went away lead to the new place
    old["/languages/"] = "/"
    old["/play/muggu/"] = "/play/rangoli/"      # Muggu is called Rangoli now (owner, 23 Dec 2026)
    for L in langs.LANGS:                 # the 16 languages switched off (owner, 23 Dec 2026): their pages lead home
        old["/%s/" % L[1]] = "/"
        vow, con = L[8].split(), L[9].split()
        for part in (["vowels", "consonants"] if vow else ["letters"]) + ["words"]:
            old["/%s/tracing/%s/" % (L[1], part)] = "/"
    for path, text in list(pages.items()) + [("/maths/number-skate/", skate_page())] + [(f[0], fun_page(*f)) for f in FUNS] + [(p, moved(t)) for p, t in old.items()]:
        d = os.path.join(HERE, *[p for p in path.split("/") if p])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(text)
    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % "".join("<url><loc>%s%s</loc></url>\n" % (BASE, u) for u in pages))
    with open(os.path.join(HERE, "robots.txt"), "w") as fh:
        fh.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
    open(os.path.join(HERE, ".nojekyll"), "w").close()
    app_files()
    os.makedirs(os.path.join(HERE, "voice"), exist_ok=True)
    with open(os.path.join(HERE, "voice", "list.json"), "w", encoding="utf-8") as fh:
        json.dump(voice_list(), fh, ensure_ascii=False, indent=0)
    print("✅ %d pages" % len(pages))


if __name__ == "__main__":
    main()
