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
WORK = [("site", "Web projects", ["WordPress, Elementor", "or custom PHP"]), ("server", "Hosting and cloud", ["Servers, migrations", "and steady uptime"]),
        ("shop", "E-commerce", ["WooCommerce stores,", "like Nakhra Swag"]), ("plan", "Technical planning", ["What to build first,", "and in what order"]),
        ("brand", "Brand-led products", ["From the first idea", "to the online shelf"])]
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


def scene(kind):
    """Small moving scenes on a 200 x 110 stage, all original."""
    if kind == "site":      # a page that builds itself
        blocks = [(14, 32, 92, 34, SKY), (14, 74, 42, 24, BLUE), (62, 74, 44, 24, BLUE), (114, 32, 72, 9, NIGHT), (114, 47, 58, 7, SKY), (114, 60, 64, 7, SKY), (114, 79, 46, 19, LAMP)]
        return (f'<rect width="200" height="110" rx="9" fill="#FFFFFF"/><path d="M0 20V9a9 9 0 0 1 9-9h182a9 9 0 0 1 9 9v11z" fill="{NIGHT}"/>'
                + "".join(f'<circle cx="{12+i*12}" cy="10" r="3.4" fill="{c}"/>' for i, c in enumerate((BLUE, SKY, LAMP)))
                + "".join(f'<rect class="bd" style="animation-delay:{i*.28:.2f}s" x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>' for i, (x, y, w, h, c) in enumerate(blocks)))
    if kind == "server":    # a rack with a live pulse
        rack = "".join(f'<rect y="{i*38}" width="86" height="32" rx="6" fill="{NIGHT}"/><circle class="bk" style="animation-delay:{i*.4}s" cx="15" cy="{16+i*38}" r="4.5" fill="{LAMP}"/>'
                       f'<path d="M32 {16+i*38}h42" stroke="{SKY}" stroke-width="4" stroke-linecap="round" stroke-dasharray="6 9"/>' for i in range(3))
        return rack + f'<path class="pl" pathLength="100" d="M86 54h22l8-26 14 52 10-38 7 12h53" fill="none" stroke="{LAMP}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "shop":      # a T-shirt drops into a parcel
        return (f'<g class="dr"><path d="M80 6l-22 13 9 17 10-5v35h46V31l10 5 9-17-22-13c-4 9-36 9-40 0z" fill="{BLUE}"/><circle cx="100" cy="40" r="7" fill="{LAMP}"/></g>'
                f'<path d="M52 58h96v46a6 6 0 0 1-6 6H58a6 6 0 0 1-6-6z" fill="{NIGHT}"/><path d="M52 58l-16 15 16 7zM148 58l16 15-16 7z" fill="{DEEP}"/><path d="M90 58h20v18l-10-6-10 6z" fill="{LAMP}"/>')
    if kind == "plan":      # a schedule filling in
        bars = [(0, 74, SKY), (44, 82, BLUE), (90, 62, LAMP), (128, 72, SKY)]
        return ("".join(f'<path d="M{i*50} 0v110" stroke="{BLUE}" stroke-width="1.5" opacity=".6"/>' for i in range(5))
                + "".join(f'<rect class="gr" style="animation-delay:{i*.5}s" x="{x}" y="{8+i*26}" width="{w}" height="17" rx="8.5" fill="{c}"/>' for i, (x, w, c) in enumerate(bars)))
    return ("".join(f'<g class="fan" style="--r:{r}deg;animation-delay:{i*.12:.2f}s"><rect x="78" y="4" width="46" height="100" rx="7" fill="{c}"/><rect x="84" y="80" width="34" height="17" rx="3" fill="#FFFFFF"/></g>'
                    for i, (r, c) in enumerate(((-42, NIGHT), (-14, DEEP), (14, BLUE), (42, LAMP)))))


def board(n):
    """The work he is open to: five illustrated panels and a way to get in touch."""
    look = {"site": (BLUE, "#FFFFFF", "#FFFFFF"), "server": (DEEP, "#FFFFFF", PALE), "shop": (PALE, NIGHT, DEEP), "plan": (DEEP, "#FFFFFF", PALE), "brand": (SKY, NIGHT, NIGHT)}
    css = ("<style>.bd{animation:bd 7s ease-out infinite backwards}@keyframes bd{0%{opacity:0;transform:translateY(8px)}7%,92%{opacity:1;transform:none}100%{opacity:0}}"
           ".bk{animation:bk 1.4s steps(1) infinite}@keyframes bk{50%{opacity:.25}}"
           ".pl{stroke-dasharray:100;animation:pl 3.2s linear infinite}@keyframes pl{0%{stroke-dashoffset:100}55%,80%{stroke-dashoffset:0}100%{stroke-dashoffset:-100}}"
           ".dr{animation:dr 4s ease-in infinite}@keyframes dr{0%{transform:translateY(-14px);opacity:0}15%,45%{transform:none;opacity:1}75%,100%{transform:translateY(56px);opacity:1}}"
           ".gr{transform-box:fill-box;transform-origin:left;animation:gr 6s ease-out infinite backwards}@keyframes gr{0%{transform:scaleX(0)}14%,94%{transform:none}100%{transform:scaleX(0)}}"
           ".fan{transform-origin:101px 118px;transform:rotate(var(--r));animation:fan 5s ease-in-out infinite}@keyframes fan{0%,100%{transform:rotate(calc(var(--r)*.45))}35%,75%{transform:rotate(var(--r))}}"
           ".ar{animation:ar 1.8s ease-in-out infinite}@keyframes ar{50%{transform:translateX(7px)}}</style>")
    # x, y, width, height, scene scale, text beside the scene?
    if n:
        w, cta = 420, 5 * 174 + 16
        spots = [(16, 16 + i * 174, 388, 162, .82, True) for i in range(5)]
    else:
        w, cta = 840, 24 + 206 + 16 + 250 + 16
        spots = [(24, 24, 456, 206, 1.12, True), (496, 24, 320, 206, .78, False)] + [(24 + i * 269.33, 246, 253.33, 250, .98, False) for i in range(3)]
    b = ""
    for (kind, title, sub), (x, y, cw, ch, k, side) in zip(WORK, spots):
        bg, ink, soft = look[kind]; sw, sh = 200 * k, 110 * k
        if side:
            tx, ty, sx, sy = x + (18 if n else 26), y + ch / 2 - 18, x + cw - sw - (16 if n else 26), y + (ch - sh) / 2
        else:
            tx, ty, sx, sy = x + 22, y + ch - 70, x + 22 + (cw - 44 - sw) / 2, y + 26
            if kind == "server":
                sx, sy = x + 24, y + 20
        fs = 20 if n else 25
        head = ([title] if not (n and len(title) > 13) else title.rsplit(" ", 1))
        ty -= (len(head) - 1) * 12
        clip = f'<clipPath id="b{kind}"><rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" rx="14"/></clipPath>'
        b += (f'{clip}<g clip-path="url(#b{kind})"><rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" fill="{bg}"/>'
              f'<g transform="translate({sx:.1f} {sy:.1f}) scale({k})">{scene(kind)}</g></g>')
        for j, q in enumerate(head):
            b += t(round(tx, 1), round(ty + j * 23, 1), q, fs, ink, "b")
        ty += (len(head) - 1) * 23
        for j, q in enumerate(sub):
            b += t(round(tx, 1), round(ty + (23 if n else 27) + j * (19 if n else 22), 1), q, 14.5 if n else 17, soft)
    ch = 64; cw = w - (32 if n else 48); x = (w - cw) / 2
    b += f'<rect x="{x}" y="{cta}" width="{cw}" height="{ch}" rx="14" fill="{LAMP}"/>'
    b += t(x + (18 if n else 26), cta + 40, "Message me on LinkedIn", 21 if n else 25, NIGHT, "b")
    if not n:
        b += t(x + cw - 80, cta + 39, "Kolkata or remote", 19, NIGHT, "", "end")
    b += f'<g class="ar"><path d="M{x+cw-58} {cta+32}h28m-11-11l11 11-11 11" fill="none" stroke="{NIGHT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>'
    h = cta + ch + (16 if n else 24)
    return svg(w, h, f'{css}<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/>' + b, "Open to: " + ", ".join(x[1] for x in WORK) + ". Kolkata or remote. Message me on LinkedIn.")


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


def go(x, y, label, ink, size=19):
    """Link line with a nudging arrow."""
    return (t(x, y, label, size, ink, "b") + f'<g class="ar"><path d="M{x+sum(.28 if c in "ilt " else .56 for c in label)*size+12:.0f} {y-6}h22m-9-9l9 9-9 9" fill="none" stroke="{ink}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></g>')


ARROW = ".ar{animation:ar 1.8s ease-in-out infinite}@keyframes ar{50%{transform:translateX(6px)}}"


def clientlix(n):
    """Project card: an invoice that fills in and gets stamped."""
    w, h = (420, 536) if n else (840, 300)
    css = (f"<style>{ARROW}.ln{{transform-box:fill-box;transform-origin:left;animation:ln 8s ease-out infinite backwards}}@keyframes ln{{0%{{transform:scaleX(0)}}8%,95%{{transform:none}}100%{{transform:scaleX(0)}}}}"
           ".st{transform-box:fill-box;transform-origin:center;transform:rotate(-12deg);animation:st 8s ease-in infinite}@keyframes st{0%,40%{opacity:0;transform:rotate(-12deg) scale(2)}44%,95%{opacity:1;transform:rotate(-12deg)}100%{opacity:0;transform:rotate(-12deg)}}</style>")
    bar = lambda x, y, wd, c, i, hh=9: f'<rect class="ln" style="animation-delay:{i*.22:.2f}s" x="{x}" y="{y}" width="{wd}" height="{hh}" rx="{hh/2}" fill="{c}"/>'
    inv = f'<rect x="10" y="12" width="250" height="300" rx="10" fill="{NIGHT}" opacity=".45"/><rect width="250" height="300" rx="10" fill="#FFFFFF"/><rect width="250" height="10" fill="{BLUE}"/>'
    inv += t(22, 44, "Tax invoice", 21, NIGHT, "b") + bar(168, 32, 60, SKY, 0)
    for i, wd in enumerate((96, 122, 80)):
        inv += bar(22, 68 + i * 26, wd, SKY, i + 1) + bar(184, 68 + i * 26, 44, NIGHT, i + 1.5)
    inv += f'<path d="M22 146h206" stroke="{SKY}" stroke-width="2" stroke-dasharray="3 5"/>'
    for i, tax in enumerate(("CGST", "SGST")):
        inv += t(22, 172 + i * 25, tax, 16, DEEP) + bar(184, 162 + i * 25, 44, SKY, i + 5)
    inv += t(22, 228, "Total", 19, NIGHT, "b") + bar(166, 216, 62, BLUE, 7.5, 13)
    stamp = f'<g class="st"><rect x="66" y="112" width="122" height="52" rx="8" fill="#FFFFFF" stroke="{LAMP}" stroke-width="5"/>' + t(127, 149, "PAID", 32, "#B97A00", "b", "middle") + "</g>"
    clip = f'<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath>'
    pos = "translate(84 26) scale(.98)" if n else "translate(550 30) scale(1)"
    b = f'{clip}{css}<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{DEEP}"/><g transform="{pos}">{inv}{stamp}</g>'
    x = 24 if n else 34
    if n:
        b += f'<rect y="272" width="{w}" height="{h-272}" fill="{DEEP}"/>'
    y = 316 if n else 68
    b += t(x, y, "Clientlix", 34 if n else 42, "#FFFFFF", "b") + t(x, y + 30, "Billing and client management for Medialix", 18 if n else 21, PALE)
    chips = ["GST invoicing", "Signed updates", "Session protection", "Audit log"]
    cx, cy = x, y + 50
    for c in chips:
        fs = 15 if n else 17; cw = round(len(c) * fs * .53 + 24)
        if cx + cw > (w - 20 if n else 520):
            cx, cy = x, cy + 38
        b += f'<rect x="{cx}" y="{cy}" width="{cw}" height="30" rx="8" fill="{BLUE}"/>' + t(cx + cw / 2, cy + 21, c, fs, "#FFFFFF", "", "middle")
        cx += cw + 8
    b += t(x, cy + 58, "PHP, built on ClientFence and FOSSBilling", 15.5 if n else 17, PALE)
    b += go(x, h - 26, "See the code", "#FFFFFF", 20)
    return svg(w, h, b + "</g>", "Clientlix: billing and client management for Medialix, in PHP. Built on the open-source ClientFence and FOSSBilling, with GST invoicing, signed updates, session protection and an audit log added.")


def card(title, lines, link, bg, soft, art, css):
    """Half-width project card, 412 x 400."""
    b = (f'<clipPath id="c"><rect width="412" height="400" rx="14"/></clipPath><style>{ARROW}{css}</style><g clip-path="url(#c)"><rect width="412" height="400" fill="{bg}"/>{art}'
         + t(26, 272, title, 34, "#FFFFFF", "b") + "".join(t(26, 302 + i * 25, q, 18.5, soft) for i, q in enumerate(lines)) + go(26, 374, link, "#FFFFFF", 19) + "</g>")
    return svg(412, 400, b, f"{title}: {' '.join(lines)}")


def nakhra(_):
    """T-shirts swaying on a rail."""
    art = f'<rect width="412" height="222" fill="{DEEP}"/><path d="M0 34h412" stroke="{PALE}" stroke-width="7"/>'
    tee = "M-22 40l-26 17 11 21 12-6v62h50V72l12 6 11-21-26-17c-7 13-37 13-44 0z"
    prints = [f'<circle cy="90" r="13" fill="{NIGHT}"/>', f'<path d="M-16 96l8-18 8 18 8-18 8 18" fill="none" stroke="{LAMP}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
              f'<path d="M-15 80h30M-15 91h30M-15 102h30" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>', f'<path d="M0 76l5 10 11 1-8 8 2 11-10-5-10 5 2-11-8-8 11-1z" fill="{LAMP}"/>']
    for i, (c, pr) in enumerate(zip((LAMP, BLUE, "#FFFFFF", NIGHT), prints)):
        art += (f'<g transform="translate({58+i*99} 34) scale(1.12)"><g class="sw" style="animation-delay:{-i*.7}s"><path d="M0 0c0-9 9-6 7 1s-7 6-7 14l-24 26M0 15l24 26" fill="none" stroke="{SKY}" stroke-width="3.5" stroke-linecap="round"/>'
                f'<path d="{tee}" fill="{c}"/>{pr}</g></g>')
    return card("Nakhra Swag", ["My casual-wear brand: a WooCommerce", "store, plus a Flutter app"], "Visit the store", BLUE, "#FFFFFF", art,
                ".sw{transform-origin:0 0;animation:sw 4.2s ease-in-out infinite}@keyframes sw{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}")


def portfolio(_):
    """A little desktop where windows open one after another."""
    win = lambda i, x, y, w, h, body: (f'<g class="wn" style="animation-delay:{i*.7}s"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#FFFFFF"/><path d="M{x} {y+20}v-12a8 8 0 0 1 8-8h{w-16}a8 8 0 0 1 8 8v12z" fill="{NIGHT}"/>'
                                       f'<path d="M{x+w-17} {y+6}l8 8m0-8l-8 8" stroke="{PALE}" stroke-width="2.4" stroke-linecap="round"/>{body}</g>')
    art = f'<rect width="412" height="222" fill="{SKY}"/><circle cx="330" cy="250" r="170" fill="{BLUE}" opacity=".45"/><circle cx="360" cy="270" r="130" fill="{BLUE}" opacity=".6"/>'
    for i, c in enumerate((LAMP, "#FFFFFF", DEEP)):
        art += f'<rect x="20" y="{20+i*52}" width="30" height="26" rx="6" fill="{c}"/><rect x="18" y="{51+i*52}" width="34" height="5" rx="2.5" fill="{NIGHT}" opacity=".55"/>'
    art += win(0, 78, 22, 172, 118, "".join(f'<rect x="{92+k%3*50}" y="{54+k//3*40}" width="40" height="30" rx="5" fill="{c}"/>' for k, c in enumerate((BLUE, SKY, LAMP, PALE, BLUE, DEEP))))
    art += win(1, 212, 62, 176, 106, f'<circle cx="242" cy="118" r="18" fill="{BLUE}"/><path d="M274 102h92M274 118h72M274 134h84" stroke="{SKY}" stroke-width="7" stroke-linecap="round"/>')
    art += f'<rect y="222" width="412" height="178" fill="{DEEP}"/><rect y="188" width="412" height="34" fill="{NIGHT}"/><g class="bt"><circle cx="150" cy="205" r="11" fill="{LAMP}"/></g>' + "".join(f'<rect x="{174+i*30}" y="195" width="20" height="20" rx="5" fill="{c}"/>' for i, c in enumerate((BLUE, SKY, PALE, BLUE)))
    art += f'<rect x="352" y="201" width="42" height="7" rx="3.5" fill="{PALE}"/>'
    return card("Portfolio", ["My site, built to work like a desktop.", "Open the Start menu and look around."], "Open the desktop", DEEP, PALE, art,
                ".wn{transform-box:fill-box;transform-origin:center bottom;animation:wn 8s ease-out infinite backwards}@keyframes wn{0%{opacity:0;transform:translateY(40px) scale(.6)}6%,93%{opacity:1;transform:none}100%{opacity:0;transform:translateY(40px) scale(.6)}}"
                ".bt{animation:bt 8s infinite}@keyframes bt{0%,10%,100%{opacity:1}5%{opacity:.4}}")


for name, fn in dict(header=header, terminal=terminal, tools=tools, impact=impact, timeline=timeline, board=board, quote=quote).items():
    save(OUT, name, fn)
# The project cards are red.
RED = {NIGHT: "#1C070B", DEEP: "#6B1019", BLUE: "#DB2137", SKY: "#FF9298", PALE: "#FCE4E2"}


def red(svg_text):
    for a, b in RED.items():
        svg_text = svg_text.replace(a, b)
    return svg_text


save(OUT, "clientlix", lambda n: red(clientlix(n)))
for name, fn in dict(nakhra=nakhra, portfolio=portfolio).items():
    (OUT / f"{name}.svg").write_text(red(fn(False)), encoding="utf-8")
