"""Redraws the static graphics. Edit the text below, then run: python scripts/draw_profile.py"""
import pathlib
from style import *

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
IMPACT = [("3+ years", "building Nakhra Swag,", "a casual-wear brand"), ("3 brands", "with tech I lead: Medialix,", "Nakhra Swag, Ezee2Host"),
          ("7 phases", "shipped in the first", "Clientlix release"), ("2 AWS", "Educate certificates:", "compute, generative AI")]
TOOLS = [("Js", "JavaScript"), ("Php", "PHP"), ("Py", "Python"), ("Jv", "Java"), ("Rs", "Rust"), ("Ht", "HTML"), ("Cs", "CSS"), ("Sq", "MySQL"),
         ("Fl", "Flutter"), ("Wp", "WordPress"), ("Wo", "WooCommerce"), ("El", "Elementor"), ("Aw", "AWS"), ("Lx", "Linux"), ("Ai", "Generative AI")]
BOARD = ["Web projects", "E-commerce systems", "Hosting and cloud", "Technical planning", "Brand-led products"]
QUOTE = ["Someone opens their business", "on this code every morning.", "Build it that way."]
STOPS = [("Jan 2023", "Nakhra Swag", "Co-founded"), ("Mar 2023", "AWS Educate", "Compute"),
         ("Aug 2024", "BCom (Hons)", "Bhawanipur College"), ("May 2025", "AWS Educate", "Generative AI")]
ROUTES = [("Technical Lead", "Medialix Communications", BLUE), ("CEO & Co-Founder", "Nakhra Swag", LAMP), ("Technical Head", "Ezee2Host", PALE)]


def bridge(w, deck, top):
    """Cantilever truss after the Howrah Bridge."""
    a, c = w * .27, w * .73
    pts = [(-10, deck - 26), (a, top), (w * .42, deck - 44), (w * .58, deck - 44), (c, top), (w + 10, deck - 26)]
    def y(x):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x0 <= x <= x1:
                k = (x - x0) / (x1 - x0)
                k = k ** 1.35 if y1 < y0 else 1 - (1 - k) ** 1.35
                return y0 + (y1 - y0) * k
        return deck
    n = 40; xs = [w * i / n for i in range(n + 1)] + [a, c]; xs.sort()
    d = "M" + "L".join(f"{x:.1f} {y(x):.1f}" for x in xs)
    for i, x in enumerate(xs):
        d += f"M{x:.1f} {deck}V{y(x):.1f}"
        if i:
            p = xs[i - 1]
            d += f"M{p:.1f} {deck}L{x:.1f} {y(x):.1f}" if (p < a or w / 2 < p < c) else f"M{p:.1f} {y(p):.1f}L{x:.1f} {deck}"
    s = f'<path d="{d}" fill="none" stroke="{SKY}" stroke-width="1.6" opacity=".75"/>'
    for x in (a, c):
        s += f'<path d="M{x-5} {top}h10l5 {deck+34-top}h-20z" fill="{SKY}"/>'
    return s + f'<rect x="-5" y="{deck}" width="{w+10}" height="7" fill="{PALE}"/>'


GLYPH = {"N": "1000111001101011001110001100011000 1", "A": "01110100011000111111100011000110001", "M": "10001110111010110101100011000110001",
         "E": "11111100001000011110100001000011111", "H": "10001100011000111111100011000110001", "R": "11110100011000111110101001001010001",
         "O": "01110100011000110001100011000101110", "T": "11111001000010000100001000010000100"}


def letters(word, x, y, p, col, delay):
    """5x7 dot letters that light up left to right, like a tram destination board."""
    s = ""
    for i, ch in enumerate(word):
        g = GLYPH[ch].replace(" ", "")
        for c in range(5):
            on = "".join(f"M{x+(i*6+c)*p+p/2:.1f} {y+r*p+p/2:.1f}h0" for r in range(7) if g[r * 5 + c] == "1")
            s += f'<path class="lt" style="animation-delay:{delay+(i*6+c)*.035:.2f}s" d="{on}" stroke="{col}" stroke-width="{p*.84:.1f}"/>'
    return s


def portrait(x, y, p):
    """The photo as dots. Bands appear in turn, then a glow keeps sweeping across."""
    rows = (pathlib.Path(__file__).parent / "portrait.txt").read_text().split()
    bands = {}
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            if v != "0":
                bands.setdefault((r + c) // 7, {}).setdefault(int(v), []).append(f"M{x+c*p:.1f} {y+r*p:.1f}h0")
    s = ""
    for k, lv in sorted(bands.items()):
        s += f'<g class="pb" style="animation-delay:{k*.09:.2f}s"><g class="sw" style="animation-delay:{3+k*.13:.2f}s">'
        for v, d in sorted(lv.items()):
            col = (DEEP, DEEP, BLUE, BLUE, BLUE, SKY, SKY, PALE)[v - 1]
            s += f'<path d="{"".join(d)}" stroke="{col}" stroke-width="{p*(.34+.075*v):.2f}"/>'
        s += "</g></g>"
    return s


def header(n):
    w, h = (420, 700) if n else (840, 460)
    b = (f'<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>'
         "<style>path{stroke-linecap:round;fill:none}.pb,.lt{animation:in .6s ease-out backwards}.sw{animation:sw 7s ease-in-out infinite}"
         "@keyframes in{from{opacity:0}}@keyframes sw{0%,16%,100%{opacity:1}8%{opacity:.35}}"
         f".tr{{animation:go 22s linear infinite}}@keyframes go{{from{{transform:translateX(-110px)}}to{{transform:translateX(540px)}}}}</style>"
         f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{NIGHT}"/>')
    if n:
        b += letters("NAMAN", 26, 34, 12.6, "#FFFFFF", .2) + letters("MEHROTRA", 26, 140, 7.8, LAMP, 1)
        b += t(26, 230, "Technical Lead, Medialix", 22) + t(26, 260, "Co-Founder, Nakhra Swag", 22)
        b += t(26, 296, "কলকাতা", 21, SKY, "bn") + t(110, 295, "Kolkata", 20, SKY, "b")
        return svg(w, h, b + portrait(34, 318, 4.85) + "</g>", LABEL, True)
    b += portrait(30, 24, 5.55)
    b += letters("NAMAN", 446, 46, 12, "#FFFFFF", .2) + letters("MEHROTRA", 446, 150, 7.4, LAMP, 1)
    b += t(446, 240, "Technical Lead, Medialix", 22) + t(446, 268, "Co-Founder, Nakhra Swag", 22)
    b += t(794, 240, "কলকাতা", 22, SKY, "bn", "end") + t(794, 266, "Kolkata", 19, SKY, "b", "end")
    tram = (f'<rect width="70" height="20" rx="4" y="-21" fill="#FFFFFF"/><rect y="-9" width="70" height="7" fill="{BLUE}"/>'
            + "".join(f'<rect x="{6+i*12}" y="-18" width="9" height="7" rx="1" fill="{LAMP}"/>' for i in range(5)))
    b += (f'<svg x="446" y="290" width="350" height="130" viewBox="0 0 350 130"><g transform="translate(0 110)"><g class="tr">{tram}</g></g>'
          + bridge(350, 110, 14) + "</svg>")
    return svg(w, h, b + "</g>", LABEL, True)


LABEL = "Naman Mehrotra, drawn in dots. Technical Lead at Medialix and Co-Founder of Nakhra Swag, Kolkata"


def tools(n):
    """A keyboard of tools. Keys are pressed one after another."""
    per = [4, 4, 4, 3] if n else [8, 7]
    w, h = (420, 536) if n else (840, 280)
    kw = 82; gap = 96 if n else 98
    b = (f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/><style>.k{{animation:pr {len(TOOLS)*.5}s infinite}}.g{{opacity:0;animation:gl {len(TOOLS)*.5}s infinite}}'
         "@keyframes pr{0%,5%,100%{transform:none}2%{transform:translateY(6px)}}@keyframes gl{0%,7%,100%{opacity:0}2%{opacity:1}}</style>")
    i = 0
    for r, cnt in enumerate(per):
        for c in range(cnt):
            sym, name = TOOLS[i]
            x = (21 if n else 30 + r * 48) + c * gap; y = 24 + r * 130; d = f'style="animation-delay:{i*.5}s"'
            b += f'<rect x="{x}" y="{y+8}" width="{kw}" height="76" rx="11" fill="{DEEP}"/><g class="k" {d}><rect x="{x}" y="{y}" width="{kw}" height="74" rx="11" fill="{BLUE}"/>'
            b += f'<rect class="g" {d} x="{x}" y="{y}" width="{kw}" height="74" rx="11" fill="{LAMP}"/>' + t(x + kw / 2, y + 49, sym, 34, "#FFFFFF", "b", "middle")
            b += "</g>" + t(x + kw / 2, y + 106, name, 14.5, PALE, "", "middle")
            i += 1
    return svg(w, h, b, "Tools: " + ", ".join(x for _, x in TOOLS))


def board(n):
    """Departure board of the work he is open to."""
    w, h = (420, 372) if n else (840, 372)
    b = (f'<rect width="{w}" height="{h}" rx="14" fill="{DEEP}"/><style>.f{{transform-box:fill-box;transform-origin:center;animation:fl .45s ease-out backwards}}'
         "@keyframes fl{from{transform:scaleY(0)}}.on{animation:bk 2.4s steps(1) infinite}@keyframes bk{50%{opacity:.25}}</style>")
    b += t(24, 45, "Kolkata or remote", 25, "#FFFFFF", "b")
    cols = 21; x0 = 24; pw = (w - 48 - (0 if n else 150)) / cols
    for r, line in enumerate(BOARD):
        y = 66 + r * 57
        for c in range(cols):
            ch = line.upper()[c] if c < len(line) else ""
            b += (f'<g class="f" style="animation-delay:{r*.35+c*.04:.2f}s"><rect x="{x0+c*pw:.1f}" y="{y}" width="{pw-2:.1f}" height="44" rx="3" fill="{NIGHT}"/>'
                  + (t(round(x0 + c * pw + pw / 2 - 1, 1), y + 30, ch, 20 if n else 25, LAMP, "b", "middle") if ch.strip() else "") + "</g>")
        if not n:
            b += f'<circle class="on" style="animation-delay:{r*.3}s" cx="694" cy="{y+22}" r="7" fill="{LAMP}"/>' + t(712, y + 29, "Available", 20, "#FFFFFF")
    return svg(w, h, b, "Open to: " + ", ".join(BOARD) + ". Kolkata or remote.")


def impact(n):
    w, h = (420, 300) if n else (840, 160)
    b = f'<rect width="{w}" height="{h}" rx="14" fill="{DEEP}"/>'
    for i, (big, a, c) in enumerate(IMPACT):
        x, y = (24 + i % 2 * 198, 58 + i // 2 * 138) if n else (28 + i * 202, 66)
        b += t(x, y, big, 36, "#FFFFFF", "b") + t(x, y + 30, a, 16) + t(x, y + 51, c, 16)
    return svg(w, h, b, ". ".join(" ".join(i) for i in IMPACT))


def quote(n):
    w, h = (420, 236) if n else (840, 196)
    cut = 0 if n else 620
    b = f'<path d="M0 0H{w}V{h}H0Z" fill="{PALE}"/>'
    size = 26 if n else 34
    for i, q in enumerate(QUOTE):
        b += t(28 if n else 40, (52 if n else 62) + i * (size + 8), q, size, NIGHT, "b")
    if n:
        b += f'<path d="M0 158H{w}" stroke="{DEEP}" stroke-width="2" stroke-dasharray="3 7"/>' + owl(24, 172, .32, True)
        b += t(84, 194, "Naman Mehrotra", 19, DEEP, "b") + t(84, 217, "Kolkata", 17, DEEP)
    else:
        b += f'<path d="M{cut} 0V{h}" stroke="{DEEP}" stroke-width="2" stroke-dasharray="3 7"/>' + owl(694, 20, .55, True)
        b += t(730, 152, "Naman Mehrotra", 19, DEEP, "b", "middle") + t(730, 175, "Kolkata", 17, DEEP, "", "middle")
    return svg(w, h, b, " ".join(QUOTE))


def dot(x, y, col=PALE, r=10):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{NIGHT}" stroke="{col}" stroke-width="5"/>'


def timeline(n):
    if n:
        w, h, x = 420, 690, 46
        b = f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/>'
        ys = [48 + i * 88 for i in range(4)]
        b += f'<path d="M{x} {ys[0]}V400" stroke="{SKY}" stroke-width="7"/>'
        for i, (_, _, col) in enumerate(ROUTES):
            rx, ry = 70 - i * 24, 476 + i * 78
            b += f'<path d="M{x} 400C{x} 425 {rx} 420 {rx} 446V{ry}" stroke="{col}" stroke-width="7" fill="none"/>'
        for y, (d, a, c) in zip(ys, STOPS):
            b += dot(x, y) + t(100, y - 8, d, 17, SKY) + t(100, y + 16, a, 23, "#FFFFFF", "b") + t(100, y + 38, c, 18)
        b += dot(x, 400, LAMP, 13) + t(100, 408, "Nov 2025: three routes at once", 19, LAMP, "b")
        for i, (a, c, col) in enumerate(ROUTES):
            rx, ry = 70 - i * 24, 476 + i * 78
            b += dot(rx, ry, col) + t(100, ry + 3, a, 23, "#FFFFFF", "b") + t(100, ry + 26, c, 18)
    else:
        w, h, y = 840, 400, 200
        b = f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/>'
        xs = [38, 150, 262, 374]; j = 500
        b += f'<path d="M{xs[0]} {y}H{j}" stroke="{SKY}" stroke-width="8"/>'
        for i, (a, c, col) in enumerate(ROUTES):
            ry = 88 + i * 112
            b += f'<path d="M{j} {y}C{j+40} {y} {j+20} {ry} {j+66} {ry}H806" stroke="{col}" stroke-width="8" fill="none"/>' + dot(806, ry, col)
            b += t(j + 72, ry - 18, a, 23, "#FFFFFF", "b") + t(j + 72, ry + 28, c, 18)
        for i, (x, (d, a, c)) in enumerate(zip(xs, STOPS)):
            up = i % 2 == 0; ty = y - 92 if up else y + 52
            b += f'<path d="M{x} {y}V{y-30 if up else y+30}" stroke="{SKY}" stroke-width="2"/>' + dot(x, y)
            b += t(x - 12, ty, d, 17, SKY) + t(x - 12, ty + 25, a, 22, "#FFFFFF", "b") + t(x - 12, ty + 47, c, 17)
        b += dot(j, y, LAMP, 14) + t(j, y - 28, "Nov 2025", 19, LAMP, "b", "end")
    lab = "; ".join(" ".join(s) for s in STOPS) + "; Nov 2025 to now: " + "; ".join(f"{a}, {c}" for a, c, _ in ROUTES)
    return svg(w, h, b, lab.replace("&", "and"))


for name, fn in dict(header=header, tools=tools, impact=impact, timeline=timeline, board=board, quote=quote).items():
    save(OUT, name, fn)
