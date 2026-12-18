"""pictures.py — our own small drawings for the words that have no emoji (planets, shapes, a few Indian things), 200 × 200, same ink as art.py."""
import math

from art import INK, e, ln, p, pic, q


def _ring(cx, cy, rx, ry, col, w=10, front=True):
    """half of a ring: the back half is drawn before the planet, the front half after it"""
    a, b = (0, 180) if front else (180, 360)
    pts = [(cx + rx * math.cos(math.radians(t)), cy + ry * math.sin(math.radians(t))) for t in range(a, b + 1, 10)]
    return '<path d="M%s" fill="none" stroke="%s" stroke-width="%d"/>' % (" L".join("%.1f %.1f" % v for v in pts), col, w)


def planet(base, bands=(), spots=(), r=70):
    out = q(base, e(100, 100, r))
    for y, h, c in bands:
        out += '<clipPath id="c%s%d"><circle cx="100" cy="100" r="%d"/></clipPath>' % (base[1:], y, r)
        out += '<path d="M20 %d Q100 %d 180 %d V%d Q100 %d 20 %dZ" fill="%s" stroke="none" clip-path="url(#c%s%d)"/>' % (y, y - 8, y, y + h, y + h - 8, y + h, c, base[1:], y)
    for x, y, rr, c in spots:
        out += '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s" stroke="none"/>' % (x, y, rr, rr * .7, c)
    return out + '<circle cx="100" cy="100" r="%d" fill="none"/>' % r + '<path d="M62 64q14-14 34-18" fill="none" stroke="#fff" stroke-width="7" opacity=".45"/>'


def space():
    sun = q("#FFB928", "".join('<path d="M90 26L100 4L110 26Z" transform="rotate(%d 100 100)"/>' % a for a in range(0, 360, 30))) + q("#FFD84D", e(100, 100, 66)) + \
        '<g fill="#FFB928" stroke="none" opacity=".5"><circle cx="80" cy="120" r="8"/><circle cx="124" cy="82" r="6"/><circle cx="118" cy="128" r="4"/></g>'
    return {
        "Sun": pic(sun),
        "Mercury": pic(planet("#A39A92", spots=((76, 84, 10, "#857B73"), (120, 120, 13, "#857B73"), (118, 74, 6, "#857B73"), (84, 128, 7, "#857B73")), r=52)),
        "Venus": pic(planet("#F2C46D", bands=((70, 12, "#E6AE50"), (108, 14, "#F8D88E"), (138, 10, "#E6AE50")), r=62)),
        "Earth": pic(planet("#3A8EE6", spots=()) + '<g fill="#4DBB6B"><path d="M60 72Q72 54 92 62Q100 76 88 86Q94 104 78 112Q62 104 66 88Q52 84 60 72Z"/><path d="M116 98Q136 90 146 104Q150 124 134 138Q118 142 114 124Q104 110 116 98Z"/><path d="M110 44Q126 40 134 52Q122 58 112 54Z"/></g>'
                     + '<g fill="#fff" stroke="none" opacity=".85"><path d="M40 104q14-8 30-2q-14 8-30 2zM124 70q16-8 34-2q-16 8-34 2z"/></g><circle cx="100" cy="100" r="70" fill="none"/>'),
        "Mars": pic(planet("#D9603B", spots=((80, 80, 12, "#B8452A"), (122, 118, 16, "#B8452A"), (124, 76, 7, "#E88A5E")), r=56) + '<path d="M88 46q12-4 24 0" stroke="#fff" stroke-width="6" fill="none"/>'),
        "Jupiter": pic(planet("#E9C89A", bands=((50, 10, "#C98A5B"), (74, 12, "#F3DDBE"), (96, 14, "#C98A5B"), (124, 10, "#B87444"), (146, 10, "#DDB58A")), r=80) + q("#C0563A", e(128, 112, 16, 10))),
        "Saturn": pic(_ring(100, 104, 92, 26, "#9C7440", 13, False) + planet("#EBCB8B", bands=((76, 12, "#D9AE62"), (104, 12, "#F5DFA8"), (124, 10, "#D9AE62")), r=56) + _ring(100, 104, 92, 26, "#9C7440", 13, True)),
        "Uranus": pic(planet("#8FE0E6", bands=((90, 10, "#A9ECF0"),), r=60) + '<path d="M74 30Q100 60 126 170" fill="none" stroke="#BDEFF2" stroke-width="5" opacity=".9"/>'),
        "Neptune": pic(planet("#3D63D9", bands=((80, 10, "#5A80EA"), (118, 8, "#2E4FB8")), r=60) + q("#2A43A0", e(120, 90, 10, 6))),
        "Moon": pic(q("#E6E2D6", e(100, 100, 62)) + '<g fill="#C9C3B2" stroke="none"><circle cx="78" cy="82" r="12"/><circle cx="122" cy="112" r="16"/><circle cx="116" cy="70" r="7"/><circle cx="82" cy="126" r="8"/></g><circle cx="100" cy="100" r="62" fill="none"/>'),
    }


def shapes():
    star = " ".join("%.1f %.1f" % (100 + (78 if i % 2 == 0 else 34) * math.sin(math.pi * i / 5), 106 - (78 if i % 2 == 0 else 34) * math.cos(math.pi * i / 5)) for i in range(10))
    hexa = " ".join("%.1f %.1f" % (100 + 74 * math.cos(math.pi * i / 3), 100 + 74 * math.sin(math.pi * i / 3)) for i in range(6))
    return {
        "Circle": pic(q("#E8445A", e(100, 100, 72))), "Square": pic(q("#2C8CEB", p("M34 34H166V166H34Z"))), "Triangle": pic(q("#2FB463", p("M100 26L176 164H24Z"))),
        "Rectangle": pic(q("#F79A1E", p("M16 56H184V144H16Z"))), "Star": pic(q("#FFD23D", p("M" + star + "Z"))),
        "Heart": pic(q("#FF6FA5", p("M100 170C40 128 18 98 26 68C34 40 70 32 100 62C130 32 166 40 174 68C182 98 160 128 100 170Z"))),
        "Oval": pic(q("#8E44D9", e(100, 100, 82, 54))), "Diamond": pic(q("#30C2C8", p("M100 18L170 100L100 182L30 100Z"))),
        "Half circle": pic(q("#FF8A3D", p("M20 132A80 80 0 0 1 180 132Z"))), "Hexagon": pic(q("#7BAE3F", p("M" + hexa + "Z"))),
    }


def others():
    lotus_p = lambda a, c: '<path d="M100 150Q70 110 100 50Q130 110 100 150Z" fill="%s" transform="rotate(%d 100 150)"/>' % (c, a)  # noqa: E731
    jas = "".join('<ellipse cx="100" cy="64" rx="15" ry="30" transform="rotate(%d 100 96)"/>' % a for a in range(0, 360, 72))
    mari = "".join('<circle cx="%.1f" cy="%.1f" r="%d"/>' % (100 + rr * math.cos(t), 96 + rr * math.sin(t), s) for rr, n, s in ((58, 16, 18), (38, 12, 16), (18, 7, 13)) for t in [2 * math.pi * i / n for i in range(n)])
    return {
        "Lotus": pic(q("#57B8EE", p("M10 164Q100 140 190 164V196H10Z")) + q("#4DBB6B", e(46, 170, 34, 9), e(160, 172, 28, 8)) + lotus_p(-60, "#F7A6C4") + lotus_p(60, "#F7A6C4") + lotus_p(-30, "#F47BB0") + lotus_p(30, "#F47BB0") + lotus_p(0, "#FF9CC6")),
        "Jasmine": pic(q("#4DBB6B", p("M98 120H104V190H98Z"), p("M100 160Q62 160 56 134Q94 130 100 154Z")) + q("#FFFFFF", jas) + q("#F3E3A0", e(100, 96, 13))),
        "Marigold": pic(q("#4DBB6B", p("M96 140H104V194H96Z")) + '<g fill="#F7861B" stroke="#C9631A" stroke-width="2.5">%s</g>' % mari + q("#FFB928", e(100, 96, 10))),
        "Swing": pic(ln("M30 190L50 20M170 190L150 20", 8) + ln("M40 20H160", 8) + ln("M72 22V128M128 22V128", 4) + q("#E8445A", p("M60 128H140V144H60Z"))),
        "Slide": pic(ln("M40 190V60M76 190V60", 7) + ln("M40 90H76M40 120H76M40 150H76", 5) + q("#2C8CEB", p("M72 60H88Q120 60 150 150Q160 180 184 184V196Q150 196 138 160Q112 80 76 76Z"))),
        "Slate": pic(q("#B0713A", p("M22 30H178V176H22Z")) + q("#22362E", p("M36 44H164V162H36Z")) + '<path d="M74 132L100 70L126 132M84 110H116" fill="none" stroke="#fff" stroke-width="7"/>'),
        "Watering can": pic(q("#2FB463", p("M50 80H130V170H50Z"), p("M130 100L182 60L188 70L136 120Z")) + ln("M60 80Q90 40 120 80", 7) + q("#7FD0F5", p("M182 58l12-6 4 10-10 6z"))),
        "Shovel": pic(q("#C98A4B", p("M94 10H106V120H94Z"), p("M80 10H120V24H80Z")) + q("#9AA3AE", p("M70 118H130V160Q100 196 70 160Z"))),
        "Kettle": pic(q("#E8445A", p("M44 90Q44 60 100 60Q156 60 156 90V160Q156 176 140 176H60Q44 176 44 160Z"), p("M156 100L190 82L192 92L160 124Z")) + ln("M70 60Q100 20 130 60", 7) + q("#3A3A40", e(100, 56, 10, 6))),
        "Fridge": pic(q("#E9F3F8", p("M50 10H150V190H50Z")) + ln("M50 70H150", 5) + ln("M66 30V54M66 86V126", 6) + q("#FFD23D", e(120, 140, 8)) + q("#E8445A", e(98, 156, 8))),
        "Rolling pin": pic('<g transform="rotate(-25 100 100)">' + q("#D9A066", p("M40 84H160V116H40Z")) + q("#B07A42", p("M8 92H40V108H8ZM160 92H192V108H160Z")) + "</g>"),
        "Cutting board": pic(q("#D9A066", p("M30 50H150Q170 50 170 70V150Q170 170 150 170H30Q20 170 20 150V70Q20 50 30 50Z")) + q("#B07A42", e(150, 72, 7)) + q("#E8445A", e(70, 118, 22, 16)) + q("#7BD06A", e(116, 120, 14, 20))),
        "Idli": pic(q("#C9C3B2", e(100, 140, 80, 26)) + q("#FFFDF4", e(66, 112, 34, 22), e(134, 112, 34, 22), e(100, 86, 34, 22)) + q("#F79A1E", e(150, 156, 16, 8))),
        "Dosa": pic(q("#E6E6EA", e(100, 140, 86, 30)) + q("#E9B65A", p("M20 126Q100 60 180 126Q100 150 20 126Z")) + '<path d="M60 112q20-10 40-6M110 100q20-4 40 8" fill="none" stroke="#C98A3B" stroke-width="4"/>'),
        "Laddu": pic(q("#FFFFFF", e(100, 160, 80, 20)) + q("#F7A928", e(70, 120, 32), e(130, 120, 32), e(100, 82, 32)) + '<g fill="#E07B24" stroke="none"><circle cx="62" cy="112" r="4"/><circle cx="138" cy="126" r="4"/><circle cx="104" cy="74" r="4"/><circle cx="90" cy="90" r="3"/><circle cx="76" cy="132" r="3"/></g>'),
        "Rangoli": pic("".join(q(c, '<ellipse cx="100" cy="%d" rx="%d" ry="%d" transform="rotate(%d 100 100)"/>' % (100 - r // 2 - 8, w, r // 2, a)) for r, w, c in ((70, 16, "#E8445A"), (48, 14, "#FFD23D"), (30, 10, "#2C8CEB")) for a in range(0, 360, 45)) + q("#2FB463", e(100, 100, 14))),
        "Banana leaf": pic(q("#2FB463", p("M20 150Q40 40 180 30Q170 150 20 150Z")) + ln("M30 140Q100 90 170 40", 5) + ln("M70 112L60 80M100 90L96 58M130 70L132 44M90 100L110 124M120 80L146 96", 3)),
        "Sugarcane": pic("".join(q("#7BAE3F", p("M%d 40H%dV190H%dZ" % (x, x + 16, x))) + ln("M%d 80H%dM%d 120H%dM%d 160H%d" % (x, x + 16, x, x + 16, x, x + 16), 4) for x in (60, 92, 124)) + q("#4DBB6B", p("M68 40Q40 10 30 20Q60 20 76 42ZM132 40Q160 10 170 20Q140 20 124 42Z"))),
        "Flute": pic('<g transform="rotate(-30 100 100)">' + q("#C98A4B", p("M10 90H190V110H10Z")) + '<g fill="%s" stroke="none">%s</g>' % (INK, "".join('<circle cx="%d" cy="100" r="4"/>' % x for x in (60, 92, 112, 132, 152))) + q("#E8445A", p("M30 88H40V112H30Z")) + "</g>"),
    }


def all_pics():
    import art
    d = dict(art.PICS)
    d.update(space())
    d.update(shapes())
    d.update(others())
    return d
