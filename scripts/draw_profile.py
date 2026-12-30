"""Redraws the static graphics. Edit the text below, then run: python scripts/draw_profile.py"""
import base64, pathlib, re
from style import *

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
IMPACT = [("3+ years", "building Nakhra Swag,", "a casual-wear brand"), ("3 brands", "with tech I lead: Medialix,", "Nakhra Swag, Ezee2Host"),
          ("7 phases", "shipped in the first", "Clientlix release"), ("2 AWS", "Educate certificates:", "compute, generative AI")]
# (logo file, name, tile colour, logo size as a share of the tile)
INK = "#1B2D57"
TOOLS = [("Languages", 0, [("javascript", "JavaScript", "#F0DB4F", 1), ("php", "PHP", "#777BB4", .7), ("python", "Python", INK, .64), ("java", "Java", "#F4F8FE", .74),
                           ("rust", "Rust", "#A5371B", .66), ("html5", "HTML", "#E34F26", .6), ("css3", "CSS", "#0B4F85", .66)]),
         ("Servers", 7, [("amazonwebservices", "AWS", "#232F3E", .7), ("linux", "Linux", INK, .72)]),
         ("Apps", 0, [("wordpress", "WordPress", "#21759B", .64), ("woocommerce", "WooCommerce", "#F4F8FE", .74), ("elementor", "Elementor", "#92003B", .58), ("flutter", "Flutter", INK, .6)]),
         ("Tools", 4, [("mysql", "MySQL", "#00618A", .72), ("git", "Git", "#F05032", .62), ("github", "GitHub", "#24292F", .66), ("githubactions", "Actions", "#2088FF", .62)])]
PROMPT = "naman@kolkata:~$ "
SKILLS = [("build", ["full-stack development", "web apps", "UI/UX"]), ("run", ["web hosting", "servers", "migrations"]),
          ("sell", ["e-commerce", "brand development", "product strategy"]), ("lead", ["team leadership", "business strategy"]),
          ("speak", ["English", "Hindi", "Bengali"])]
WORK = [("site", "Web projects"), ("cart", "E-commerce systems"), ("server", "Hosting and cloud"), ("plan", "Technical planning"), ("tag", "Brand-led products")]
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


def logo(name, x, y, size):
    """Places an official logo file from /logos, unchanged apart from size."""
    d = pathlib.Path(__file__).resolve().parent.parent / "logos"
    if (d / f"{name}.png").exists():
        data = base64.b64encode((d / f"{name}.png").read_bytes()).decode()
        return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/png;base64,{data}"/>'
    f = re.sub(r"<\?xml.*?\?>|<!--.*?-->|<title>.*?</title>", "", (d / f"{name}.svg").read_text(), flags=re.S)
    f = re.sub(r'\bid="', f'id="{name}-', f)
    f = re.sub(r"url\(#", f"url(#{name}-", f)
    f = re.sub(r'href="#', f'href="#{name}-', f)
    tag = re.search(r"<svg[^>]*>", f)[0]
    box = re.search(r'viewBox="([^"]*)"', tag)[1]
    fill = re.search(r'\bfill="([^"]*)"', tag)
    return (f'<svg xmlns:xlink="http://www.w3.org/1999/xlink" x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{box}"'
            + (f' fill="{fill[1]}"' if fill else "") + ">" + f.split(tag, 1)[1].strip())


def tools(n):
    """Real logos as app icons. A lift passes along the icons."""
    size, step, pad, cols = (76, 96, 28, 4) if n else (68, 86, 42, 9)
    row = size + 34
    total = sum(len(g) for _, _, g in TOOLS)
    b = f"<style>.k{{animation:pr {total*.4:.1f}s ease-in-out infinite}}@keyframes pr{{0%,12%,100%{{transform:none}}5%{{transform:translateY(-8px)}}}}</style>"
    i, y = 0, 26
    for title, col, items in TOOLS:
        if not n and col == 0 and i:
            y += 40 + row + 14
        x0 = pad + (0 if n else col * step)
        b += t(x0, y + 18, title, 20, "#FFFFFF", "b")
        for k, (file, name, bg, share) in enumerate(items):
            x, ty = x0 + k % cols * step, y + 36 + k // cols * row
            ic = round(size * share, 1); off = (size - ic) / 2
            b += (f'<g class="k" style="animation-delay:{i*.4:.1f}s"><clipPath id="t{i}"><rect x="{x}" y="{ty}" width="{size}" height="{size}" rx="16"/></clipPath>'
                  f'<g clip-path="url(#t{i})"><rect x="{x}" y="{ty}" width="{size}" height="{size}" fill="{bg}"/>' + logo(file, x + off, ty + off, ic)
                  + "</g></g>" + t(x + size / 2, ty + size + 20, name, 13.5, PALE, "", "middle"))
            i += 1
        if n:
            y += 36 + -(-len(items) // cols) * row + 16
    w = 420 if n else 840; h = y - 6 if n else y + 36 + row + 14
    return svg(w, h, f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/>' + b, "Tools: " + ", ".join(x[1] for _, _, g in TOOLS for x in g))


def terminal(n):
    """A command prompt that types two commands and prints the skills."""
    w, fs, lh, x0 = (420, 13, 22, 18) if n else (840, 16.5, 28, 28)
    cw = fs * .6
    lines = [("cmd", "whoami"), ("out", "Naman Mehrotra")]
    lines += [("out", r) for r in (["Technical Lead, Medialix", "Co-founder, Nakhra Swag"] if n else ["Technical Lead at Medialix, co-founder of Nakhra Swag"])]
    lines += [("cmd", "cat skills.json"), ("out", "{")]
    for i, (k, v) in enumerate(SKILLS):
        end = "," if i < len(SKILLS) - 1 else ""
        if n:
            lines.append(("key", f'  "{k}": ['))
            cur = "    "
            for j, q in enumerate(v):
                piece = f'"{q}"' + ("," if j < len(v) - 1 else "")
                if len(cur) + len(piece) > 46:
                    lines.append(("val", cur.rstrip())); cur = "    "
                cur += piece + " "
            lines += [("val", cur.rstrip()), ("key", "  ]" + end)]
        else:
            lines.append(("pair", (f'  "{k}": '.ljust(12), "[" + ", ".join(f'"{q}"' for q in v) + "]" + end)))
    lines += [("out", "}"), ("cmd", "")]
    bar = 40; h = round(bar + 22 + len(lines) * lh + 10)
    tx = lambda x, y, s, col: f'<text class="m" xml:space="preserve" x="{x:.1f}" y="{y:.1f}" font-size="{fs}" fill="{col}">' + s.replace("&", "&amp;").replace("<", "&lt;") + "</text>"
    b = (f'<clipPath id="w"><rect width="{w}" height="{h}" rx="14"/></clipPath><style>.o{{animation:ap .01s linear backwards}}@keyframes ap{{from{{opacity:0}}}}'
         ".cv{animation-name:ty;animation-fill-mode:backwards}@keyframes ty{from{transform:none}}.cu{animation:cu 1.1s steps(1) infinite}@keyframes cu{50%{opacity:0}}</style>"
         f'<g clip-path="url(#w)"><rect width="{w}" height="{h}" fill="#06102A"/>')
    clock, typed = .5, ""
    for i, (kind, s) in enumerate(lines):
        y = bar + 22 + i * lh + fs * .7
        g = lambda body: f'<g class="o" style="animation-delay:{clock:.2f}s">{body}</g>'
        if kind == "cmd":
            px = x0 + len(PROMPT) * cw
            b += g(tx(x0, y, PROMPT, SKY) + (tx(px, y, s, "#FFFFFF") if s else f'<rect class="cu" x="{px:.1f}" y="{y-fs*.82:.1f}" width="{cw:.1f}" height="{fs*1.1:.1f}" fill="{LAMP}"/>'))
            if s:
                dur = len(s) * .09; clock += .5
                b += (f'<rect class="cv" style="transform:translateX({len(s)*cw:.1f}px);animation-duration:{dur:.2f}s;animation-delay:{clock:.2f}s;animation-timing-function:steps({len(s)})" '
                      f'x="{px:.1f}" y="{y-fs:.1f}" width="{w}" height="{fs*1.5:.1f}" fill="#06102A"/>')
                clock += dur + .3
        else:
            if kind == "pair":
                b += g(tx(x0, y, s[0], LAMP) + tx(x0 + len(s[0]) * cw, y, s[1], PALE))
            else:
                b += g(tx(x0, y, s, LAMP if kind == "key" else PALE))
            clock += .16
            if lines[i + 1][0] == "cmd":
                clock += .5
    b += f'<rect width="{w}" height="{bar}" fill="{DEEP}"/>' + "".join(f'<circle cx="{24+j*22}" cy="{bar/2}" r="6.5" fill="{c}"/>' for j, c in enumerate((BLUE, SKY, LAMP)))
    b += t(w / 2, 26, "naman: skills", 16, PALE, "", "middle") + "</g>"
    return svg(w, h, b, "Command prompt. Skills: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in SKILLS), mono=True)


def icon(kind):
    """Original line icons on a 64 x 64 grid, each with one small movement."""
    line = f'fill="none" stroke="{PALE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    return {
        "site": f'<rect x="4" y="9" width="56" height="46" rx="6" {line}/><path d="M4 23h56" {line}/><path d="M14 35h18M14 44h10" {line}/><rect class="bl2" x="40" y="33" width="10" height="13" rx="2" fill="{LAMP}"/>',
        "cart": f'<g class="roll"><path d="M4 10h9l8 32h28l7-23H16" {line}/><circle cx="25" cy="53" r="5" fill="{LAMP}"/><circle cx="45" cy="53" r="5" fill="{LAMP}"/></g>',
        "server": "".join(f'<rect x="6" y="{6+i*19}" width="52" height="14" rx="4" {line}/><circle class="bl2" style="animation-delay:{i*.4}s" cx="17" cy="{13+i*19}" r="3.4" fill="{LAMP}"/><path d="M34 {13+i*19}h14" {line}/>' for i in range(3)),
        "plan": f'<circle cx="12" cy="50" r="7" {line}/><circle cx="52" cy="14" r="7" {line}/><path d="M19 50h17a9 9 0 0 0 0-18H28a9 9 0 0 1 0-18h17" {line}/><circle r="5" fill="{LAMP}"><animateMotion dur="4s" repeatCount="indefinite" path="M12 50h24a9 9 0 0 0 0-18H28a9 9 0 0 1 0-18h24"/></circle>',
        "tag": f'<g class="sway"><path d="M8 8h24l25 25a5 5 0 0 1 0 7L40 57a5 5 0 0 1-7 0L8 32z" {line}/><circle cx="21" cy="21" r="5" fill="{LAMP}"/></g>',
    }[kind]


def board(n):
    """The work he is open to, one panel each."""
    w, cols, pad, gap = (420, 2, 16, 12) if n else (840, 3, 24, 16)
    cw, ch = (w - 2 * pad - (cols - 1) * gap) / cols, 150 if n else 164
    h = 2 * pad + -(-6 // cols) * (ch + gap) - gap
    b = (f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/><style>.bl2{{animation:bk 1.6s steps(1) infinite}}@keyframes bk{{50%{{opacity:.2}}}}'
         ".roll{animation:ro 3.6s ease-in-out infinite}@keyframes ro{0%,100%{transform:translateX(-3px)}50%{transform:translateX(5px)}}"
         ".sway{transform-origin:21px 21px;animation:sy 3.2s ease-in-out infinite}@keyframes sy{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}</style>")
    for i, (kind, name) in enumerate(WORK + [(None, None)]):
        x, y = pad + i % cols * (cw + gap), pad + i // cols * (ch + gap)
        if kind:
            b += (f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{DEEP}"/><g transform="translate({x+20} {y+22})">{icon(kind)}</g>'
                  + t(x + (14 if n else 20), y + ch - 22, name, 17 if n else 22, "#FFFFFF", "b"))
        else:
            b += (f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{BLUE}"/>'
                  + t(x + 20, y + 50, "Kolkata", 24 if n else 28, "#FFFFFF", "b") + t(x + 20, y + 80, "or remote", 24 if n else 28, "#FFFFFF", "b")
                  + t(x + 20, y + ch - 22, "Message me", 18 if n else 20, "#FFFFFF")
                  + f'<path d="M{x+cw-46} {y+ch-28}h22m-9-9l9 9-9 9" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(w, h, b, "Open to: " + ", ".join(x for _, x in WORK) + ". Kolkata or remote.")


def impact(n):
    w, h = (420, 300) if n else (840, 160)
    b = f'<rect width="{w}" height="{h}" rx="14" fill="{DEEP}"/>'
    for i, (big, a, c) in enumerate(IMPACT):
        x, y = (24 + i % 2 * 198, 58 + i // 2 * 138) if n else (28 + i * 202, 66)
        b += t(x, y, big, 36, "#FFFFFF", "b") + t(x, y + 30, a, 16) + t(x, y + 51, c, 16)
    return svg(w, h, b, ". ".join(" ".join(i) for i in IMPACT))


def quote(n):
    """The closing quote in painted lettering, written on line by line, then signed."""
    w, h, size, lh, x, y0 = (420, 300, 35, 46, 28, 62) if n else (840, 260, 54, 66, 44, 78)
    b = (f'<clipPath id="q"><rect width="{w}" height="{h}" rx="14"/></clipPath><style>.w{{animation:wr 1.1s ease-in-out backwards;transform:translateX({w}px)}}'
         f'@keyframes wr{{from{{transform:none}}}}</style><g clip-path="url(#q)"><rect width="{w}" height="{h}" fill="{PALE}"/>')
    cover = lambda x, y, wd, ht, d: f'<rect class="w" style="animation-delay:{d}s" x="{x}" y="{y}" width="{wd}" height="{ht}" fill="{PALE}"/>'
    for i, q in enumerate(QUOTE):
        b += t(x, y0 + i * lh, q, size, BLUE if i == 2 else NIGHT, "y")
    for i in range(3):
        b += cover(0, y0 + i * lh - size * .82, w, lh + 1, .4 + i * 1.0)
    if n:
        b += f'<path d="M0 206H{w}" stroke="{DEEP}" stroke-width="2" stroke-dasharray="3 7"/>' + owl(28, 222, .36, True)
        b += t(98, 252, "Naman Mehrotra", 29, DEEP, "y") + cover(94, 222, w, 42, 3.4) + t(98, 277, "Kolkata", 17, DEEP)
    else:
        b += f'<rect x="606" width="{w-606}" height="{h}" fill="{PALE}"/><path d="M606 0V{h}" stroke="{DEEP}" stroke-width="2" stroke-dasharray="3 7"/>' + owl(676, 28, .68, True)
        b += t(723, 202, "Naman Mehrotra", 31, DEEP, "y", "middle") + cover(612, 172, w, 42, 3.4) + t(723, 229, "Kolkata", 17, DEEP, "", "middle")
    return svg(w, h, b + "</g>", " ".join(QUOTE) + " Naman Mehrotra", script=True)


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


for name, fn in dict(header=header, terminal=terminal, tools=tools, impact=impact, timeline=timeline, board=board, quote=quote).items():
    save(OUT, name, fn)
