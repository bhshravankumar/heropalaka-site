"""make_media.py — the files that are not web pages: the Telugu worksheets (PDF) and the pictures WhatsApp shows for a shared link.
Run only when the letters or the look change (needs playwright):   python3 make_media.py && python3 build.py"""
import base64
import os
import re

from playwright.sync_api import sync_playwright

import build
import telugu

HERE = build.HERE


def b64(p):
    with open(os.path.join(HERE, "assets", p), "rb") as fh:
        return base64.b64encode(fh.read()).decode()


FONT = "".join("@font-face{font-family:%s;src:url(data:font/woff2;base64,%s);unicode-range:%s}" % (n, b64("fonts/" + f), r) for n, f, r in (
    ("Mandali", "mandali-te.woff2", "U+0C00-0C7F,U+200C-200D"), ("Mandali", "mandali-la.woff2", "U+0000-00FF,U+2013-2014,U+00B7"),
    ("Rama", "ramabhadra-te.woff2", "U+0C00-0C7F,U+200C-200D"), ("Rama", "ramabhadra-la.woff2", "U+0000-00FF")))
LOGO = "data:image/webp;base64," + b64("img/logo-en.webp")


def row(it, word):
    num = ""
    if len(it["s"]) > 1:
        for k, d in enumerate(it["s"]):
            x, y = map(float, re.match(r"M([\d.-]+) ([\d.-]+)", d).groups())
            num += '<circle cx="%g" cy="%g" r="4.2" fill="#E86A7A"/><text x="%g" y="%g" font-size="6" fill="#fff" text-anchor="middle" font-weight="700">%d</text>' % (x, y, x, y + 2.1, k + 1)
    else:
        num = '<circle cx="%s" cy="%s" r="3.4" fill="#E86A7A"/>' % re.match(r"M([\d.-]+) ([\d.-]+)", it["s"][0]).groups()
    big = "".join('<path d="%s" stroke="#CFE3F3" stroke-width="%g"/>' % (d, it["w"]) for d in it["s"]) + "".join('<path d="%s" stroke="#2A78AB" stroke-width="1.3"/>' % d for d in it["s"])
    dots = "".join('<path d="%s" stroke="#8a8a8a" stroke-width="1.9" stroke-linecap="butt" stroke-dasharray="2 2.4"/>' % d for d in it["s"])
    g = '<svg viewBox="-3 -3 106 106"><g fill="none" stroke-linecap="round" stroke-linejoin="round">%s</g>%s</svg>'
    return '<div class="r"><div class="m">%s<b>%s</b></div>%s</div>' % (g % (big, num), word, ("<div>%s</div>" % (g % (dots, ""))) * 4)


def sheets(sets):
    out = ""
    for title, its, letters in sets:
        pages = [list(zip(its, letters))[i:i + 6] for i in range(0, len(its), 6)]
        for n, p in enumerate(pages):
            out += '<section><header><img src="%s"><h1>%s</h1><span>పేరు: ______________________</span></header>%s<footer>వేలితో రాయండి: www.heropalaka.com · Free forever · %d / %d</footer></section>' % (
                LOGO, title, "".join(row(it, le[1]) for it, le in p), n + 1, len(pages))
    return """<!doctype html><html lang="te"><head><meta charset="utf-8"><title>HERO Palaka – Telugu letters worksheets</title><style>%s@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Mandali}
section{width:210mm;height:296.5mm;padding:9mm 11mm 6mm;break-after:page;display:flex;flex-direction:column}section:last-child{break-after:auto}header{display:flex;align-items:center;gap:4mm;height:17mm}header img{width:16mm}h1{font:400 8mm Rama;margin:0;color:#22332D;flex:1}header span{font-size:4mm;color:#666}
.r{display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm;margin-top:2.5mm;height:41mm}.r div{border:.3mm solid #ddd;border-radius:3mm;display:grid;place-items:center;position:relative}.r svg{width:33mm;height:33mm}.m{background:#FFFBEF;align-content:center}.m svg{width:29mm!important;height:29mm!important}.m b{font-size:4.6mm;line-height:6mm;height:6mm;color:#9A6200}
footer{margin-top:auto;text-align:center;color:#777;font-size:3.6mm}</style></head><body>%s</body></html>""" % (FONT, out)


def card(letters, line1):
    """1200 × 630: Hero's slate with letters, Sravani beside it"""
    with open(os.path.join(HERE, "assets/img/sravani-wave.svg"), encoding="utf-8") as fh:
        girl = fh.read()
    cols = ["#FFD84D", "#8FE3FF", "#FF9CC6"]
    n = len(letters)
    w = {1: 4.2, 3: 1.62}[n]
    wr = "".join('<g transform="translate(%g %g) scale(%g)" stroke="%s" stroke-width="7.5">%s</g>' % (300 - n * w * 52 + k * w * 104, 215 - w * 50, w, cols[k], "".join('<path d="%s"/>' % d for d in s)) for k, s in enumerate(letters))
    return """<!doctype html><meta charset="utf-8"><style>%s*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;background:linear-gradient(120deg,#FFF3C9,#FFE3EC 60%%,#DDF0FF);font-family:Mandali;position:relative;overflow:hidden}
.s{position:absolute;left:50px;top:66px;width:700px}.g{position:absolute;right:36px;bottom:-8px;width:400px;height:480px;overflow:hidden}.g svg{width:400px}.n{position:absolute;right:151px;top:8px;width:170px}
h1{position:absolute;left:50px;width:700px;bottom:24px;margin:0;text-align:center;font:400 46px/1.25 Rama;color:#22332D}p{position:absolute;left:50px;width:700px;margin:0}</style>
<svg class="s" viewBox="0 0 600 385"><rect width="600" height="380" rx="40" fill="#8F5527"/><rect y="-4" width="600" height="376" rx="40" fill="#B9783F"/><rect x="28" y="26" width="544" height="318" rx="24" fill="#22362E"/><g transform="translate(0 -30)" fill="none" stroke-linecap="round" stroke-linejoin="round">%s</g></svg>
<img class="n" src="%s"><div class="g">%s</div><h1>%s</h1>""" % (FONT, wr, LOGO, girl, line1)


def main():
    a, h = telugu.ACHULU, telugu.HALLULU
    va, vh = ("అచ్చులు", a, telugu.LETTERS), ("హల్లులు", h, telugu.CONSONANTS)
    for d in ("pdf", "share"):
        os.makedirs(os.path.join(HERE, "assets", d), exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        g = b.new_page(viewport={"width": 1200, "height": 630})
        for name, sets in (("telugu-achulu", [va]), ("telugu-hallulu", [vh]), ("telugu-aksharalu-52", [va, vh])):
            g.set_content(sheets(sets))
            g.evaluate("document.fonts.ready")
            g.pdf(path=os.path.join(HERE, "assets/pdf", name + ".pdf"), prefer_css_page_size=True, print_background=True)
        caps = {it["n"]: it["s"] for it in build.TRACE_PAGES[2][4]}
        for name, ls, t in (("home", [caps["A"], a[0]["s"], build.DIGITS["1"]], "Learn, write and play!"), ("telugu", [x["s"] for x in a[:3]], "తెలుగు అక్షరాలు వేలితో రాద్దాం!")):
            g.set_content(card(ls, t))
            g.evaluate("document.fonts.ready")
            g.wait_for_timeout(300)
            g.screenshot(path=os.path.join(HERE, "assets/share", name + ".jpg"), type="jpeg", quality=86)
        b.close()


if __name__ == "__main__":
    main()
