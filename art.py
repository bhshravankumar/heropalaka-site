"""art.py — our own drawings (nobody else's), 200 × 200: the pictures of Colouring and Puzzle, a few of Words, and the little friends of the first page.
A part a child can colour is <g class="r" data-c="its usual colour">…</g>; everything else is drawn on top and stays."""
import math

INK = "#3A2A26"


def r(c, *shapes):
    return '<g class="r" data-c="%s" fill="%s">%s</g>' % (c, c, "".join(shapes))


def p(d):
    return '<path d="%s"/>' % d


def e(x, y, a, b=None, t=0):
    return '<ellipse cx="%g" cy="%g" rx="%g" ry="%g"%s/>' % (x, y, a, b or a, ' transform="rotate(%g %g %g)"' % (t, x, y) if t else "")


def ln(d, w=4):
    return '<path d="%s" fill="none" stroke-width="%g"/>' % (d, w)


MV0, MV1 = '<g class="mv">', '</g><!--mv-->'      # the part that comes alive when the colouring is finished (the background stays)


def eye(x, y, s=1.0):
    return '<g stroke="none" class="ey"><ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="#2A1A14"/><circle cx="%g" cy="%g" r="%g" fill="#fff"/></g>' % (x, y, 5.5 * s, 7 * s, x - 1.6 * s, y - 2.6 * s, 2.2 * s)


def cheeks(x1, x2, y):
    return '<g stroke="none" fill="#FF8FA0" opacity=".45"><ellipse cx="%g" cy="%g" rx="8" ry="5"/><ellipse cx="%g" cy="%g" rx="8" ry="5"/></g>' % (x1, y, x2, y)


def scene(sky="#BFE6FF", ground="#9BD770", y=150, sun=True):
    return (r(sky, p("M0 0H200V200H0Z")) + (r("#FFD84D", e(168, 32, 15)) if sun else "") + r(ground, p("M-4 %d Q50 %d 100 %d T204 %d V204 H-4Z" % (y, y - 14, y - 2, y - 4))))


def sit(c, belly, ears, over="", feet=None, mid=""):
    """a small animal sitting and looking at you: body, tummy, paws, ears behind the head, the head, its face"""
    return (mid + r(c, e(100, 146, 37, 40)) + r(belly, e(100, 152, 21, 26)) + r(feet or c, e(76, 182, 17, 10), e(124, 182, 17, 10)) + ears + r(c, e(100, 82, 46, 41)) + over)


def animals():
    A = []
    A.append(("Elephant", scene() + MV0 + r("#A9B8C9", e(100, 142, 46, 42)) + r("#93A4B8", p("M66 160h26v24q-13 6-26 0zM108 160h26v24q-13 6-26 0z")) + r("#A9B8C9", e(46, 82, 33, 38), e(154, 82, 33, 38)) + r("#F7B5C2", e(45, 84, 20, 25), e(155, 84, 20, 25))
              + r("#B9C7D6", p("M100 38C136 38 146 66 142 90C138 110 124 114 115 115C114 134 116 146 128 146C134 146 135 138 134 134C146 138 144 162 124 162C96 162 88 140 86 115C76 114 62 110 58 90C54 66 64 38 100 38Z")) + eye(80, 82) + eye(120, 82) + cheeks(70, 130, 98) + ln("M89 126q10 5 24 0M91 138q11 4 23-1", 2.5)))
    petals = "".join('<ellipse cx="100" cy="66" rx="17" ry="52" transform="rotate(%d 100 124)"/>' % a for a in (-78, -52, 52, 78))
    petals2 = "".join('<ellipse cx="100" cy="66" rx="17" ry="52" transform="rotate(%d 100 124)"/>' % a for a in (-26, 26, 0))
    spot = "".join('<ellipse cx="100" cy="36" rx="9" ry="12" transform="rotate(%d 100 124)"/>' % a for a in (-78, -52, -26, 0, 26, 52, 78))
    spot2 = "".join('<circle cx="100" cy="38" r="4.500" transform="rotate(%d 100 124)"/>' % a for a in (-78, -52, -26, 0, 26, 52, 78))
    A.append(("Peacock", scene(sun=False, y=160) + MV0 + r("#4DBB6B", petals) + r("#7BD06A", petals2) + r("#FFC93C", spot) + r("#2C6FD6", spot2) + ln("M92 170v18M108 170v18M84 190h14M102 190h14", 4)
              + r("#2F7BE0", p("M100 72C116 72 118 88 114 100C134 118 134 172 100 174C66 172 66 118 86 100C82 88 84 72 100 72Z")) + r("#7FC4FF", e(100, 144, 17, 22)) + r("#F79A1E", p("M94 96h12l-6 12z")) + eye(93, 86, .7) + eye(107, 86, .7) + ln("M100 72V58M93 73l-6-12M107 73l6-12", 3) + r("#FFC93C", e(100, 55, 4.5), e(86, 59, 4.5), e(114, 59, 4.5))))
    A.append(("Fish", r("#BDEBF7", p("M0 0H200V200H0Z")) + r("#F3D9A0", p("M-4 176Q40 160 100 172T204 168V204H-4Z")) + r("#52B86B", p("M22 180Q12 150 24 132Q34 152 28 180ZM40 180Q36 158 48 146Q54 164 48 180Z")) + MV0 + r("#9B6FE0", p("M146 100C164 70 184 64 190 70C180 88 180 112 190 130C184 136 164 130 146 100Z"))
              + r("#9B6FE0", p("M76 62Q100 24 128 62ZM92 138Q104 166 126 136Z")) + r("#5B8DEF", e(94, 100, 62, 42)) + r("#FFD84D", p("M78 60Q94 100 78 140Q90 143 100 142Q116 100 100 58Q88 58 78 60ZM122 64Q134 100 122 136L136 131Q148 100 136 69Z")) + r("#B79AF0", p("M92 98Q112 88 116 104Q110 118 92 112Z")) + eye(56, 92, 1.3) + ln("M40 112q10 10 20 3") + r("#FFFFFF", e(22, 66, 8), e(34, 44, 5.5), e(20, 28, 4))))
    A.append(("Butterfly", scene() + MV0 + r("#F47BB0", p("M96 92C70 30 14 34 18 74C20 104 62 112 96 104ZM104 92C130 30 186 34 182 74C180 104 138 112 104 104Z")) + r("#9B6FE0", p("M96 106C60 106 34 128 46 154C60 176 92 150 97 118ZM104 106C140 106 166 128 154 154C140 176 108 150 103 118Z"))
              + r("#FFD84D", e(50, 72, 14), e(150, 72, 14)) + r("#7FDBFF", e(66, 138, 10), e(134, 138, 10)) + r("#FFFFFF", e(76, 88, 7), e(124, 88, 7)) + ln("M94 68Q88 46 74 42M106 68Q112 46 126 42", 3.5) + r("#6B4A3A", p("M100 88C110 88 110 150 100 160C90 150 90 88 100 88Z")) + r("#FFCFA8", e(100, 78, 15)) + eye(94, 77, .7) + eye(106, 77, .7) + ln("M95 85q5 4 10 0", 2.5)))
    A.append(("Cow", scene() + MV0 + sit("#FFFFFF", "#F6E3D0", r("#FFFFFF", p("M62 66Q34 50 24 68Q34 90 62 84ZM138 66Q166 50 176 68Q166 90 138 84Z")) + r("#F0D9A8", p("M70 52Q56 36 64 22Q74 38 86 44ZM130 52Q144 36 136 22Q126 38 114 44Z")),
              r("#8A5A3C", p("M108 42C134 44 148 64 145 88C134 98 112 92 108 78Z"), p("M66 128Q84 124 82 142Q72 156 64 146Z")) + r("#F9B7C0", e(100, 104, 31, 20)) + eye(80, 76) + eye(120, 76) + '<g stroke="none" fill="#8E4A55"><ellipse cx="89" cy="101" rx="4" ry="5"/><ellipse cx="111" cy="101" rx="4" ry="5"/></g>' + ln("M90 114q10 6 20 0", 3), "#6B4A3A")
              + r("#FFC93C", p("M92 126h16l4 14h-24z"))))
    A.append(("Dog", scene() + MV0 + sit("#E0A765", "#FFEBCB", r("#E0A765", p("M132 160Q166 156 164 122Q174 120 176 132Q176 174 130 176Z")),
              r("#FFEBCB", e(100, 100, 25, 19)) + r("#9A623A", p("M62 54Q30 52 32 96Q36 116 52 108Q62 92 64 72ZM138 54Q170 52 168 96Q164 116 148 108Q138 92 136 72Z")) + eye(82, 78) + eye(118, 78) + r("#4A302A", p("M90 88Q100 82 110 88Q108 98 100 99Q92 98 90 88Z")) + r("#FF7F93", p("M93 106Q100 110 107 106V116Q100 124 93 116Z")) + ln("M100 98v7M86 103q7 7 14 2q7 5 14-2", 3)) + r("#E8445A", p("M72 118Q100 134 128 118L130 127Q100 143 70 127Z")) + r("#FFD84D", e(100, 138, 7))))
    A.append(("Cat", scene() + MV0 + sit("#F9A94B", "#FFF1DA", r("#F9A94B", p("M130 170Q172 172 168 130Q166 116 176 108Q190 122 184 146Q176 186 130 184Z"), p("M60 62L56 22L90 44ZM140 62L144 22L110 44Z")) + r("#F7B5C2", p("M66 50L64 34L78 43ZM134 50L136 34L122 43Z")),
              r("#E07B24", p("M92 42L94 60L100 64L106 60L108 42Q100 39 92 42ZM56 74L70 78L57 84ZM144 74L130 78L143 84Z")) + r("#FFF1DA", e(90, 102, 13, 11), e(110, 102, 13, 11)) + eye(80, 80, 1.1) + eye(120, 80, 1.1) + r("#E8637A", p("M94 92h12l-6 7z")) + ln("M100 99v4M62 98l-22-4M62 104l-22 4M138 98l22-4M138 104l22 4", 2.5))))
    mane = p("M" + " ".join("%.1f %.1f" % v for v in [(100, 20)]) + "".join("Q%.1f %.1f %.1f %.1f" % q for q in _scallop(100, 80, 56, 12, 78)) + "Z")
    A.append(("Lion", scene() + MV0 + sit("#F7C25C", "#FFEBC2", r("#F7C25C", p("M132 168Q166 168 166 132L174 132Q176 178 132 178Z")) + r("#C46A28", e(170, 124, 11, 13)) + r("#D9803A", mane) + r("#F7C25C", e(62, 50, 13), e(138, 50, 13)),
              r("#FFEBC2", e(90, 102, 14, 12), e(110, 102, 14, 12)) + eye(80, 80) + eye(120, 80) + r("#8A4A2A", p("M91 90h18l-9 10z")) + ln("M100 99v5", 3) + cheeks(66, 134, 98))))
    A.append(("Rabbit", scene() + MV0 + sit("#F3EDE6", "#FFFFFF", r("#F3EDE6", p("M74 56C52 30 50 0 66 2C84 6 92 30 92 50ZM126 56C148 30 150 0 134 2C116 6 108 30 108 50Z")) + r("#F9B7C8", p("M76 46C64 30 60 12 67 12C76 16 84 32 84 44ZM124 46C136 30 140 12 133 12C124 16 116 32 116 44Z")),
              eye(81, 80, 1.1) + eye(119, 80, 1.1) + r("#F48AA0", p("M93 92h14l-7 8z")) + ln("M100 100v4M90 107q5 4 10-2q5 6 10 2", 3) + cheeks(68, 132, 98)) + r("#F7862E", p("M108 136Q122 130 128 142L98 174Q94 166 108 136Z")) + r("#4DBB6B", p("M122 136Q120 118 130 114Q132 122 130 128Q140 120 146 126Q142 138 128 142Z"))))
    A.append(("Duck", r("#CDEEFF", p("M0 0H200V200H0Z")) + r("#FFD84D", e(168, 32, 15)) + r("#FFFFFF", p("M24 48q0-12 13-12q6-12 19-6q14-3 15 10q8 1 8 8z")) + MV0 + r("#FFD23D", p("M34 112Q30 92 46 100Q64 112 88 108Q118 104 150 110Q178 118 170 140Q160 168 106 168Q44 166 34 112Z")) + r("#FFB928", p("M62 124Q92 108 116 128Q108 154 82 150Q66 144 62 124Z"))
              + r("#FFD23D", e(136, 78, 33)) + r("#F7862E", p("M162 72Q190 70 192 82Q188 94 162 92Z")) + eye(142, 70, 1.1) + ln("M164 82h20", 3) + MV1 + r("#57B8EE", p("M-4 150Q12 140 28 150T60 150T92 150T124 150T156 150T188 150T220 150V204H-4Z")) + r("#8FD3F7", p("M-4 176Q12 166 28 176T60 176T92 176T124 176T156 176T188 176T220 176V204H-4Z"))))
    A.append(("Turtle", scene(y=140) + MV0 + r("#8CCF6A", e(52, 164, 15, 18), e(128, 164, 15, 18), p("M22 148L6 158L26 160Z")) + r("#8CCF6A", p("M134 142C142 118 138 88 162 84C188 82 194 112 180 122C166 130 160 144 152 158Z")) + r("#3E9B57", p("M18 152C18 92 54 66 90 66C128 66 160 94 158 152Z")) + r("#F2C94C", p("M78 84L102 84L112 108L90 124L68 108Z")) + r("#6CC07A", p("M60 88L70 82L60 106L36 112Q44 96 60 88ZM112 82L120 88Q136 98 142 114L120 106ZM32 122L60 116L80 130L74 144H24Q26 132 32 122ZM100 130L120 116L148 122Q152 132 152 144H106Z")) + r("#F0E0A8", p("M14 144H162Q166 160 150 160H28Q12 160 14 144Z")) + eye(166, 100, 1) + ln("M168 116q8 1 12-5", 3)))
    pet = lambda k: "".join('<ellipse cx="100" cy="42" rx="17" ry="27" transform="rotate(%d 100 78)"/>' % a for a in range(k, 360, 90))  # noqa: E731
    A.append(("Flower", scene(y=168) + MV0 + r("#4DBB6B", p("M95 100H105V168H95Z")) + r("#7BD06A", p("M96 146Q60 146 54 116Q92 112 98 140ZM104 138Q140 138 146 108Q108 104 102 132Z")) + r("#F47BB0", pet(0)) + r("#FF9CC6", pet(45)) + r("#FFD23D", e(100, 78, 22)) + eye(93, 76, .8) + eye(107, 76, .8) + ln("M93 86q7 6 14 0", 3)
              + MV1 + r("#D9703A", p("M66 160H134L126 196H74Z")) + r("#E98B52", p("M60 154H140V168H60Z"))))

    # Dec 2026: more to colour (owner: "chala content")
    A.append(("Sunflower", scene(y=170) + MV0 + r("#4DBB6B", p("M96 96H104V176H96Z")) + r("#7BD06A", p("M98 150Q58 152 48 120Q88 114 98 142ZM102 132Q142 134 152 102Q112 96 102 124Z"))
              + r("#FFC93C", "".join('<ellipse cx="100" cy="30" rx="11" ry="24" transform="rotate(%d 100 74)"/>' % a for a in range(0, 360, 30)))
              + r("#F7A928", "".join('<ellipse cx="100" cy="38" rx="8" ry="17" transform="rotate(%d 100 74)"/>' % a for a in range(15, 360, 30))) + r("#8A5733", e(100, 74, 26)) + eye(92, 70, .8) + eye(108, 70, .8) + ln("M92 84q8 7 16 0", 3) + MV1))
    lp = lambda a, c: r(c, '<path d="M100 146Q72 108 100 56Q128 108 100 146Z" transform="rotate(%d 100 146)"/>' % a)  # noqa: E731
    A.append(("Lotus", r("#CDEEFF", p("M0 0H200V200H0Z")) + r("#FFD84D", e(166, 34, 14)) + r("#57B8EE", p("M-4 128Q50 118 100 128T204 126V204H-4Z")) + r("#4DBB6B", e(40, 168, 36, 11), e(164, 178, 30, 9))
              + MV0 + r("#3E9B57", e(100, 150, 52, 12)) + lp(-62, "#F7B5CF") + lp(62, "#F7B5CF") + lp(-32, "#F47BB0") + lp(32, "#F47BB0") + lp(0, "#FF9CC6") + r("#FFD23D", e(100, 128, 10, 6)) + MV1))
    stars = "".join('<path d="M%d %dl3 7 7 3-7 3-3 7-3-7-7-3 7-3z"/>' % xy for xy in ((24, 30), (160, 20), (40, 120), (176, 96), (150, 160), (20, 176)))
    A.append(("Rocket", r("#28306B", p("M0 0H200V200H0Z")) + r("#FFE07A", stars) + r("#E6E2D6", e(168, 170, 30)) + MV0 + r("#F79A1E", p("M84 150Q100 196 116 150Z")) + r("#FFD23D", p("M90 150Q100 178 110 150Z"))
              + r("#E8445A", p("M78 112L54 150L82 142ZM122 112L146 150L118 142Z")) + r("#F3EDE6", p("M100 22C128 46 128 110 118 150H82C72 110 72 46 100 22Z")) + r("#E8445A", p("M100 22C112 32 118 44 120 56H80C82 44 88 32 100 22Z"))
              + r("#7FD0F5", e(100, 88, 15)) + MV1))
    ring = lambda a, b: '<path d="M%s" fill="none" stroke-width="12"/>' % " L".join("%.1f %.1f" % (100 + 86 * math.cos(math.radians(t)), 108 + 24 * math.sin(math.radians(t))) for t in range(a, b + 1, 10))  # noqa: E731
    A.append(("Saturn", r("#1E2452", p("M0 0H200V200H0Z")) + r("#FFE07A", stars) + MV0 + '<g stroke="#9C7440">' + ring(180, 360) + "</g>" + r("#EBCB8B", e(100, 108, 54)) + r("#D9AE62", p("M50 92Q100 80 150 92V104Q100 92 50 104Z"), p("M48 120Q100 108 152 120V130Q100 120 50 132Z"))
              + eye(86, 104, .9) + eye(114, 104, .9) + ln("M90 120q10 8 20 0", 3) + '<g stroke="#9C7440">' + ring(0, 180) + "</g>" + MV1))
    A.append(("Owl", scene(sky="#C9D8FF") + r("#8A5733", p("M10 150Q100 140 190 150V164Q100 154 10 166Z")) + MV0 + r("#9C6B44", e(100, 104, 50, 54)) + r("#E8D2AE", e(100, 118, 30, 34))
              + r("#9C6B44", p("M56 60L62 28L86 52ZM144 60L138 28L114 52Z")) + r("#FFFFFF", e(80, 84, 18), e(120, 84, 18)) + eye(80, 84, 1.2) + eye(120, 84, 1.2) + r("#F79A1E", p("M94 98h12l-6 12z"))
              + r("#F79A1E", p("M84 156l-6 10M90 156v12M116 156l6 10M110 156v12")) + MV1))
    A.append(("Snail", scene(y=160) + MV0 + r("#C9E36A", p("M30 168Q40 136 70 140H150Q170 120 172 100Q186 96 186 110Q182 150 160 168Z")) + r("#F79A1E", e(96, 116, 44))
              + r("#FFC93C", p("M96 116m-30 0a30 30 0 1 0 60 0a22 22 0 1 0 -44 0a14 14 0 1 0 28 0")) + ln("M166 100l-6-22M178 98l6-22", 3) + q_(INK, e(160, 76, 4), e(184, 74, 4)) + eye(172, 106, .7) + MV1))
    A.append(("Car", scene(y=166) + r("#9AA3AE", p("M-4 170H204V204H-4Z")) + MV0 + r("#E8445A", p("M20 140Q20 112 46 110L70 76Q78 66 92 66H128Q142 66 150 78L170 110Q184 112 184 130V150H20Z"))
              + r("#BFE6FF", p("M78 82H106V110H62ZM114 82H136L152 110H114Z")) + r("#FFD23D", e(176, 126, 7)) + r("#3A3A40", e(60, 152, 20), e(146, 152, 20)) + r("#D8D8DE", e(60, 152, 8), e(146, 152, 8)) + MV1))
    A.append(("Mango tree", scene() + MV0 + r("#8A5733", p("M88 196V120Q70 110 62 96L72 92Q86 104 94 108V90H106V110Q118 100 132 92L138 100Q120 112 112 122V196Z"))
              + r("#3E9B57", e(100, 70, 70, 54)) + r("#7BD06A", e(64, 84, 30, 22), e(138, 66, 30, 24), e(100, 40, 34, 22)) + r("#FFC93C", e(70, 104, 9, 12), e(132, 98, 9, 12), e(104, 76, 9, 12), e(150, 74, 8, 11)) + MV1))

    # Dec 2026 (2): festivals, birds, vehicles
    A.append(("Diya", r("#3B2A6B", p("M0 0H200V200H0Z")) + r("#FFE07A", stars) + r("#8A5733", p("M0 160H200V200H0Z")) + r("#D9703A", p("M40 120Q100 190 160 120Z")) + r("#F7A928", p("M34 114H166Q160 126 150 128H50Q40 126 34 114Z"))
              + r("#E8445A", e(70, 140, 7), e(100, 148, 7), e(130, 140, 7)) + MV0 + r("#FF9F1C", p("M100 112C82 96 88 72 100 50C112 72 118 96 100 112Z")) + r("#FFE14D", p("M100 108C92 98 94 84 100 74C106 84 108 98 100 108Z")) + MV1))
    A.append(("Kite", r("#BFE6FF", p("M0 0H200V200H0Z")) + r("#FFFFFF", p("M20 160q0-12 13-12q6-12 19-6q14-3 15 10q8 1 8 8z")) + r("#9BD770", p("M-4 182Q100 166 204 182V204H-4Z")) + MV0
              + r("#E8445A", p("M100 20L150 70L100 70Z")) + r("#FFD23D", p("M100 20L50 70L100 70Z")) + r("#2C8CEB", p("M50 70L100 140L100 70Z")) + r("#2FB463", p("M150 70L100 140L100 70Z"))
              + ln("M100 20V140M50 70H150", 3) + ln("M100 140Q86 160 104 172T100 196", 3) + r("#FF6FA5", p("M92 156L104 162L94 170Z")) + r("#8E44D9", p("M108 176L98 182L108 188Z")) + MV1))
    A.append(("Rangoli", r("#7A2E1E", p("M0 0H200V200H0Z")) + MV0 + r("#E8445A", "".join('<ellipse cx="100" cy="44" rx="16" ry="36" transform="rotate(%d 100 100)"/>' % a for a in range(0, 360, 45)))
              + r("#FFD23D", "".join('<ellipse cx="100" cy="66" rx="11" ry="22" transform="rotate(%d 100 100)"/>' % a for a in range(22, 360, 45))) + r("#2FB463", e(100, 100, 26)) + r("#2C8CEB", e(100, 100, 13))
              + r("#FFFFFF", "".join('<circle cx="100" cy="14" r="5" transform="rotate(%d 100 100)"/>' % a for a in range(0, 360, 45))) + MV1))
    A.append(("Sankranti pot", scene(y=160) + r("#7BAE3F", p("M44 30H54V150H44ZM146 40H156V150H146Z")) + r("#4DBB6B", p("M44 30Q20 10 14 20Q36 22 46 36ZM156 40Q180 20 186 30Q164 32 154 46Z")) + MV0
              + r("#FFFFFF", e(100, 58, 30, 14), e(78, 64, 14, 10), e(122, 64, 14, 10)) + r("#D9703A", p("M58 80Q50 150 100 160Q150 150 142 80Z")) + r("#E98B52", p("M56 70H144V84H56Z")) + r("#FFD23D", p("M66 108H134V122H66Z")) + r("#2FB463", e(84, 115, 4), e(100, 115, 4), e(116, 115, 4)) + MV1))
    A.append(("Lantern", r("#2A2F6B", p("M0 0H200V200H0Z")) + r("#FFE07A", stars) + ln("M100 0V30", 3) + MV0 + r("#E8445A", p("M100 30L150 90L100 150L50 90Z")) + r("#FFD23D", p("M100 50L132 90L100 130L68 90Z"))
              + r("#F79A1E", p("M84 150H116V160H84Z")) + r("#FF6FA5", p("M88 160L84 196M100 160V198M112 160L116 196")) + MV1))
    A.append(("Parrot", scene(sky="#D7F0FF") + r("#8A5733", p("M10 140Q100 130 190 140V152Q100 142 10 154Z")) + MV0 + r("#2FB463", p("M100 50C134 50 138 92 126 120L132 176L112 150L96 176L100 130C80 116 76 50 100 50Z"))
              + r("#7BD06A", e(112, 104, 14, 26)) + r("#E8445A", p("M84 66Q70 72 72 88Q82 80 92 84Z")) + r("#FFD23D", p("M100 60C112 58 120 66 118 76H96Z")) + eye(106, 70) + r("#F79A1E", p("M96 136l-4 12M108 136l2 12")) + MV1))
    A.append(("Hen", scene() + MV0 + r("#FFFFFF", p("M60 120C60 84 84 74 104 80C110 56 140 54 146 76C150 92 140 100 132 102C150 120 140 160 100 162C70 162 60 144 60 120Z")) + r("#E8445A", p("M120 56Q124 44 132 52Q138 42 142 54Q150 50 146 62Z"), p("M150 84Q160 88 150 96Z"))
              + r("#F79A1E", p("M146 76L162 80L146 86Z")) + r("#F0D9A8", p("M78 112Q100 98 120 116Q104 136 80 130Z")) + eye(134, 72) + r("#F79A1E", p("M92 160v18M110 160v18M86 178h12M104 178h12")) + MV1))
    A.append(("Sparrow", scene(sky="#CFEAFF") + r("#8A5733", p("M0 150Q100 136 200 150V164Q100 150 0 166Z")) + MV0 + r("#B07A42", p("M50 110C50 80 80 64 110 70C140 76 150 104 140 120C128 140 70 146 50 110Z")) + r("#F3E3C8", e(104, 118, 30, 16))
              + r("#6B4A2A", p("M64 98Q90 84 112 100Q90 112 64 98Z"), p("M50 110L18 96L28 116Z")) + r("#F7A928", p("M142 96L160 100L142 106Z")) + eye(128, 92) + MV1))
    A.append(("Swan", r("#CDEEFF", p("M0 0H200V200H0Z")) + r("#FFD84D", e(168, 32, 15)) + MV0 + r("#FFFFFF", p("M40 130Q40 100 80 104Q110 108 126 120Q132 90 118 74Q106 50 126 40Q146 36 148 56L134 60Q124 70 136 92Q150 126 128 146Q96 160 60 150Q40 144 40 130Z"))
              + r("#F79A1E", p("M146 50L166 58L146 62Z")) + r("#F0F0F0", p("M60 124Q90 112 116 128Q96 144 64 140Z")) + eye(136, 50, .8) + MV1 + r("#57B8EE", p("M-4 150Q30 140 60 150T120 150T180 150T220 150V204H-4Z"))))
    A.append(("Penguin", r("#D9F2FF", p("M0 0H200V200H0Z")) + r("#FFFFFF", p("M-4 160Q100 146 204 160V204H-4Z")) + MV0 + r("#2E3440", p("M100 30C140 30 150 80 148 120C146 160 126 176 100 176C74 176 54 160 52 120C50 80 60 30 100 30Z"))
              + r("#FFFFFF", p("M100 60C126 60 132 96 130 126C128 156 116 166 100 166C84 166 72 156 70 126C68 96 74 60 100 60Z")) + r("#F79A1E", p("M92 76H108L100 88Z"), e(84, 178, 14, 6), e(116, 178, 14, 6)) + eye(88, 66, .9) + eye(112, 66, .9) + MV1))
    A.append(("Bus", scene(y=166) + r("#9AA3AE", p("M-4 170H204V204H-4Z")) + MV0 + r("#FFD23D", p("M16 60Q16 46 30 46H170Q186 46 186 62V150H16Z")) + r("#BFE6FF", p("M28 60H60V92H28ZM70 60H102V92H70ZM112 60H144V92H112ZM154 60H176V100H154Z"))
              + r("#E8445A", p("M16 112H186V122H16Z")) + r("#3A3A40", e(54, 152, 18), e(150, 152, 18)) + r("#D8D8DE", e(54, 152, 7), e(150, 152, 7)) + MV1))
    A.append(("Train", scene(y=160) + r("#8A5733", p("M-4 168H204V176H-4Z")) + MV0 + r("#E8445A", p("M30 80H110V150H30Z")) + r("#2C8CEB", p("M110 60H170V150H110Z")) + r("#BFE6FF", p("M122 72H158V100H122Z")) + r("#3A3A40", p("M44 50H64V80H44Z"))
              + r("#FFFFFF", e(54, 36, 12, 8), e(68, 22, 9, 6)) + r("#FFD23D", p("M20 140H30V120H20Z")) + r("#3A3A40", e(60, 156, 14), e(100, 156, 14), e(146, 156, 14)) + MV1))
    A.append(("Boat", r("#CDEEFF", p("M0 0H200V200H0Z")) + r("#FFD84D", e(36, 34, 15)) + MV0 + r("#FFFFFF", p("M104 30L104 120L160 120Z")) + r("#FF6FA5", p("M96 44L96 120L52 120Z")) + ln("M100 24V126", 4)
              + r("#D9703A", p("M30 126H170L150 156H50Z")) + MV1 + r("#57B8EE", p("M-4 150Q30 140 60 150T120 150T180 150T220 150V204H-4Z")) + r("#8FD3F7", p("M-4 176Q30 166 60 176T120 176T180 176T220 176V204H-4Z"))))
    A.append(("Aeroplane", r("#BFE6FF", p("M0 0H200V200H0Z")) + r("#FFFFFF", p("M24 170q0-12 13-12q6-12 19-6q14-3 15 10q8 1 8 8zM130 40q0-10 11-10q5-10 16-5q12-2 13 8q6 1 6 7z")) + MV0
              + r("#E6E9EE", p("M20 100Q20 86 40 86H160Q186 86 190 100Q186 114 160 114H40Q20 114 20 100Z")) + r("#2C8CEB", p("M80 100L60 50H80L120 100ZM80 100L60 150H80L120 100Z"), p("M24 92L14 66H30L44 92Z"))
              + r("#BFE6FF", e(150, 96, 6), e(132, 96, 6), e(168, 98, 8, 6)) + MV1))
    A.append(("Auto", scene(y=166) + r("#9AA3AE", p("M-4 170H204V204H-4Z")) + MV0 + r("#FFD23D", p("M30 70Q34 44 70 42H130Q156 44 166 70Z")) + r("#2FB463", p("M30 70H166L176 140H26Z"))
              + r("#BFE6FF", p("M120 80H150L158 116H120Z")) + r("#3A3A40", p("M40 80H100V130H40Z")) + r("#3A3A40", e(52, 152, 16), e(158, 152, 16)) + r("#D8D8DE", e(52, 152, 6), e(158, 152, 6)) + MV1))
    A.append(("Bicycle", scene(y=166) + MV0 + r("#3A3A40", e(54, 136, 32), e(146, 136, 32)) + r("#FFFFFF", e(54, 136, 24), e(146, 136, 24)) + ln("M54 136L84 92H130L146 136M84 92L100 136L130 92M100 136L54 136M76 80H96M130 92L124 70H140", 6)
              + r("#E8445A", p("M70 72H100V82H70Z")) + MV1))
    A.append(("Tractor", scene(y=160) + MV0 + r("#2FB463", p("M30 90H120V140H30Z"), p("M110 50H160V140H110Z")) + r("#BFE6FF", p("M120 60H150V92H120Z")) + r("#3A3A40", p("M40 64H52V90H40Z"))
              + r("#3A3A40", e(150, 144, 30), e(56, 152, 20)) + r("#FFD23D", e(150, 144, 12), e(56, 152, 8)) + MV1))
    A.append(("Ice cream", r("#FFE3EE", p("M0 0H200V200H0Z")) + MV0 + r("#E9B65A", p("M66 100L100 190L134 100Z")) + r("#FF9CC6", e(100, 86, 40, 32)) + r("#FFFFFF", e(80, 60, 26, 22)) + r("#8A5733", e(122, 60, 26, 22))
              + r("#E8445A", e(100, 32, 10)) + ln("M80 112L112 150M96 106L120 132M110 104L120 116", 3) + eye(88, 88, .8) + eye(112, 88, .8) + ln("M92 100q8 6 16 0", 3) + MV1))
    A.append(("Giraffe", scene() + MV0 + r("#FFC93C", p("M84 50L92 150H112L116 50Z"), e(100, 156, 40, 26), p("M80 40C80 20 124 20 124 40C124 60 80 60 80 40Z"))
              + r("#C98A3B", e(96, 80, 5, 7), e(106, 110, 5, 7), e(94, 132, 6, 5), e(84, 156, 7, 6), e(114, 160, 7, 6), e(124, 146, 5, 5)) + r("#8A5733", p("M90 24l-4-14M110 24l4-14")) + eye(92, 38, .8) + eye(110, 38, .8)
              + r("#FFC93C", p("M72 170h14v22h-14zM114 170h14v22h-14z")) + MV1))
    A.append(("Whale", r("#BDEBF7", p("M0 0H200V200H0Z")) + r("#F3D9A0", p("M-4 180Q40 170 100 178T204 174V204H-4Z")) + MV0 + r("#2C8CEB", p("M20 110C20 70 70 60 120 70C150 76 166 96 168 112C176 100 190 96 196 100C186 116 186 130 196 146C186 150 174 142 168 130C156 150 110 160 70 156C40 152 20 136 20 110Z"))
              + r("#BFE6FF", p("M30 124Q80 150 140 132Q110 156 60 150Q38 144 30 124Z")) + r("#7FD0F5", p("M70 66Q66 46 56 36M70 66Q76 44 88 36M70 66V40")) + eye(52, 104, 1.2) + ln("M36 122q10 8 22 4", 4) + MV1))
    MOVE = {'Elephant': 'sway', 'Peacock': 'sway', 'Fish': 'swim', 'Butterfly': 'fly', 'Cow': 'hop', 'Dog': 'hop', 'Cat': 'sway', 'Lion': 'hop', 'Rabbit': 'hop', 'Duck': 'swim', 'Turtle': 'walk', 'Flower': 'sway'}
    MOVE.update({"Sunflower": "sway", "Lotus": "float", "Rocket": "rocket", "Saturn": "float", "Owl": "hop", "Snail": "walk", "Car": "drive", "Mango tree": "sway", "Diya": "flick", "Kite": "fly", "Rangoli": "spin", "Sankranti pot": "hop", "Lantern": "sway",
                 "Parrot": "hop", "Hen": "hop", "Sparrow": "fly", "Swan": "swim", "Penguin": "walk", "Bus": "drive", "Train": "drive", "Boat": "float", "Aeroplane": "fly", "Auto": "drive",
                 "Bicycle": "drive", "Tractor": "drive", "Ice cream": "hop", "Giraffe": "sway", "Whale": "swim"})
    return [{"n": n, "m": MOVE.get(n, "hop"), "s": '<g stroke="%s" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">%s</g>' % (INK, (s if MV1 in s or MV0 not in s else s + MV1).replace(".500", ".5"))} for n, s in A]


def _scallop(cx, cy, r0, n, r1):
    import math
    out = []
    for i in range(n):
        a, b = 2 * math.pi * (i + .5) / n - math.pi / 2, 2 * math.pi * (i + 1) / n - math.pi / 2
        out.append((cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + (r0 + 4) * math.cos(b), cy + (r0 + 4) * math.sin(b)))
    return out


def pic(body):
    return '<svg viewBox="0 0 200 200" aria-hidden="true"><g stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">%s</g></svg>' % (INK, body)


def q_(c, *s):
    return '<g fill="%s">%s</g>' % (c, "".join(s))


def q(c, *s):
    return '<g fill="%s">%s</g>' % (c, "".join(s))


# words that old phones have no picture for
PICS = {
    "Auto": pic(q("#FFFFFF", p("M40 62H136L150 112H40Z")) + q("#3A3A40", p("M62 72H98V120H62Z")) + q("#BFE6FF", p("M108 70H130L142 108H108Z")) + q("#FFD23D", p("M24 66Q26 40 56 38H122Q140 40 146 62Q84 54 24 66Z"), p("M24 66H48V118H24Z")) + q("#2F9E55", p("M18 116H108V106H148Q180 112 184 146H18Z")) + q("#FFF6C8", e(166, 124, 8))
                + q("#3A3A40", e(54, 152, 22), e(160, 156, 17)) + q("#E6E6E6", e(54, 152, 9), e(160, 156, 6))),
    "Chair": pic(q("#E8445A", p("M54 28Q100 18 146 28V96H54Z")) + q("#C98A4B", p("M54 96H70V180H54ZM130 96H146V180H130Z")) + q("#F79A1E", p("M42 100H158V122H42Z")) + ln("M84 40V84M116 40V84", 5)),
    "Fan": pic(q("#8A8F98", p("M94 14H106V72H94Z")) + q("#C98A4B", p("M92 88L10 72Q2 92 12 108L92 100ZM108 88L190 72Q198 92 188 108L108 100ZM92 100H108L124 176Q100 188 76 176Z")) + q("#E6E6EA", e(100, 92, 24, 20)) + q("#FFD84D", e(100, 94, 9))),
    "Onion": pic(q("#7BD06A", p("M90 52Q70 30 74 10Q92 22 98 44Q104 18 124 10Q126 34 108 54Z")) + q("#D65C8C", p("M100 42Q112 62 146 76Q182 100 168 142Q150 178 100 178Q50 178 32 142Q18 100 54 76Q88 62 100 42Z")) + ln("M100 60Q62 110 88 172M100 60Q138 110 112 172M84 70Q34 110 58 162M116 70Q166 110 142 162", 4) + ln("M90 180l-6 12M100 180v13M110 180l6 12", 4)),
    "Brinjal": pic(q("#7A3FB0", p("M100 50C150 46 178 90 168 134C158 182 60 186 36 146C22 104 52 54 100 50Z")) + q("#4DBB6B", p("M92 46Q90 22 106 10L118 18Q108 30 112 46Q140 50 148 72Q126 68 118 84Q104 68 90 84Q80 66 60 72Q68 50 92 46Z")) + '<path d="M58 104Q54 130 70 146" fill="none" stroke="#fff" stroke-width="7" opacity=".5"/>'),
}

# the little friends beside the headings of the first page; a tap makes each do something
FRIENDS = {
    "sun": pic('<g class="spin">' + q("#FFB928", "".join('<path d="M88 34L100 4L112 34Z" transform="rotate(%d 100 100)"/>' % a for a in range(0, 360, 45))) + "</g>" + q("#FFD84D", e(100, 100, 56)) + eye(80, 94, 1.4) + eye(120, 94, 1.4) + cheeks(66, 134, 114) + ln("M82 116q18 18 36 0", 5)),
    "fish": pic(q("#9B6FE0", p("M146 100C166 68 188 62 194 70C184 88 184 112 194 130C188 138 166 132 146 100Z"), p("M70 62Q98 20 126 62Z")) + q("#5B8DEF", e(88, 102, 70, 46)) + q("#FFD84D", p("M92 57Q108 102 92 147L112 144Q128 102 112 60Z")) + eye(50, 92, 1.7) + ln("M30 116q12 12 24 3", 5)),
    "balloon": pic(ln("M100 142Q84 166 102 196", 4) + q("#E8445A", p("M100 10C148 10 160 60 146 92C134 122 112 132 106 136L112 148H88L94 136C88 132 66 122 54 92C40 60 52 10 100 10Z")) + eye(82, 72, 1.4) + eye(118, 72, 1.4) + ln("M86 94q14 14 28 0", 5) + '<path d="M66 40q6-12 18-14" fill="none" stroke="#fff" stroke-width="7" opacity=".7"/>'),
    "kite": pic(ln("M100 128Q80 150 100 164T96 196", 4) + q("#4FA3D9", p("M100 6L168 66L100 134L32 66Z")) + q("#FFD84D", p("M100 6L168 66H100Z"), p("M32 66H100V134Z")) + eye(84, 66, 1.3) + eye(116, 66, 1.3) + ln("M88 84q12 10 24 0", 5) + q("#E8445A", p("M86 150L104 160L88 172ZM118 152L100 162L116 172Z"))),
}
