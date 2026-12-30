"""Draws the streak, years and Clientlix progress graphics from public GitHub data. Standard library only."""
import datetime as dt, json, os, pathlib, re, sys, textwrap, urllib.request
from style import *

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def ask(q, login, token, root="user"):
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"l": login}}).encode(),
                               {"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    data = json.load(urllib.request.urlopen(r, timeout=30))
    if data.get("errors"):
        sys.exit(str(data["errors"]))
    return data["data"][root]


def fetch(login, token):
    u = ask("query($l:String!){user(login:$l){createdAt contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}", login, token)
    days = {d["date"]: d["contributionCount"] for w in u["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]}
    span = range(int(u["createdAt"][:4]), dt.date.today().year + 1)
    parts = " ".join(f'y{y}:contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z"){{contributionCalendar{{totalContributions}}}}' for y in span)
    v = ask("query($l:String!){user(login:$l){" + parts + "}}", login, token)
    return days, {y: v[f"y{y}"]["contributionCalendar"]["totalContributions"] for y in span}


def stats(days):
    seq = [days[k] for k in sorted(days)]
    best = run = 0
    for c in seq:
        run = run + 1 if c else 0
        best = max(best, run)
    tail = seq[:-1] if seq and not seq[-1] else seq   # today still has time left
    now = 0
    for c in reversed(tail):
        if not c:
            break
        now += 1
    return now, best, sum(seq), seq[-14:]


def draw(days, narrow=False):
    now, best, total, last = stats(days)
    unit = lambda n: "day" if n == 1 else "days"
    line = "The owl is awake. Keep it that way." if now else "The owl is asleep. One commit wakes it."
    w, h = (420, 456) if narrow else (840, 284)
    b = f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/>'
    ox, by = (125, 192) if narrow else (60, 222)
    b += f'<path d="M0 {by+4}C{w*.12} {by-6} {ox+90} {by+6} {ox+(230 if narrow else 215)} {by-2}" stroke="{SKY}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".55"/>'
    s = 1.0 if narrow else 1.12
    b += owl(ox, by - 171 * s, s, bool(now))
    x, y = (28, 262) if narrow else (320, 84)
    b += t(x, y, f"{now} {unit(now)}", 50, "#FFFFFF", "b") + t(x, y + 32, line, 20, SKY)
    gap, r = (27, 9) if narrow else (33, 11)
    for i, c in enumerate(last):
        lit = f'fill="{LAMP}"' if c else f'fill="none" stroke="{SKY}" stroke-opacity=".6" stroke-width="2"'
        b += f'<circle cx="{x+r+i*gap}" cy="{y+66}" r="{r}" {lit}/>'
    b += t(x, y + 100, "Last 14 days", 17, SKY)
    b += t(x, y + 146, f"{best} {unit(best)}", 25, "#FFFFFF", "b") + t(x, y + 168, "best this year", 17, SKY)
    x2 = x + (180 if narrow else 200)
    b += t(x2, y + 146, total, 25, "#FFFFFF", "b") + t(x2, y + 168, "contributions in a year", 17, SKY)
    return svg(w, h, b, f"Contribution streak: {now} {unit(now)}. Best this year: {best} {unit(best)}. {total} contributions in the last year.")


def years(data, narrow=False):
    """Contributions per year as columns of dots, one dot per two contributions (rounded up)."""
    data = dict(sorted(data.items())[-6:])
    w, h = (420, 380) if narrow else (840, 330)
    b = f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/>'
    b += "<style>.u{animation:up .5s ease-out backwards}@keyframes up{from{opacity:0;transform:translateY(14px)}}</style>"
    total = sum(data.values())
    b += t(28, 58, total, 44, "#FFFFFF", "b") + t(28, 86, "contributions since " + str(min(data)), 18, SKY)
    x0 = 28 if narrow else 330
    pitch = ((w - 28) - x0) / len(data); base = h - 56
    per = max(2, -(-max(data.values()) // 40)); cols = 4
    top = max(data, key=data.get)
    for i, (y, c) in enumerate(data.items()):
        x = x0 + i * pitch; n = -(-c // per); col = LAMP if y == top else BLUE
        for k in range(n):
            b += f'<circle class="u" style="animation-delay:{i*.25+k*.03:.2f}s" cx="{x+8+k%cols*15:.1f}" cy="{base-10-k//cols*15}" r="5.6" fill="{col}"/>'
        rows = -(-n // cols)
        b += t(round(x + 2, 1), base - 12 - rows * 15, c, 21, "#FFFFFF", "b") + t(round(x + 2, 1), base + 24, y, 18, SKY)
    if not narrow:
        b += t(28, 274, f"Each dot is up to {per}.", 16, SKY)
    else:
        b += t(28, h - 12, f"Each dot is up to {per}.", 14, SKY)
    return svg(w, h, b, "Contributions per year: " + ", ".join(f"{y}: {c}" for y, c in data.items()))


def fetch_issues(login, token, repo="clientlix-management"):
    count = "open:issues(states:OPEN){totalCount} closed:issues(states:CLOSED){totalCount}"
    r = ask("query($l:String!){repository(owner:$l,name:\"" + repo + "\"){" + count + " milestones(first:50){nodes{title " + count + "}}}}", login, token, "repository")
    num = lambda title: int((re.search(r"\d+", title) or [999])[0])
    phases = sorted(((m["title"], m["closed"]["totalCount"], m["open"]["totalCount"]) for m in r["milestones"]["nodes"]), key=lambda m: num(m[0]))
    return r["closed"]["totalCount"], r["open"]["totalCount"], phases


def progress(closed, still_open, phases, narrow=False):
    """One segment per issue. Closed ones fill from the left."""
    total = max(1, closed + still_open); pct = min(round(closed * 100 / total), 99 if still_open else 100)
    done = [p for p in phases if p[1] and not p[2]]; todo = [p for p in phases if p[2]]
    w, pad = (420, 24) if narrow else (840, 32)
    b = ("<style>.sg{animation:sg .35s ease-out backwards}@keyframes sg{from{opacity:0;transform:translateY(10px)}}"
         ".nx{animation:nx 1.8s ease-in-out infinite}@keyframes nx{50%{opacity:.35}}</style>")
    b += t(pad, 78, f"{pct}%", 64, "#FFFFFF", "b")
    if narrow:
        b += t(pad, 112, f"{closed} of {total} Clientlix issues closed", 20, PALE); top = 134
    else:
        b += t(w - pad, 52, "Clientlix", 24, "#FFFFFF", "b", "end") + t(w - pad, 79, f"{closed} of {total} issues closed", 19, PALE, "", "end"); top = 104
    n = min(total, 60); lit = round(closed / total * n); step = (w - 2 * pad + 4) / n
    for i in range(n):
        x = pad + i * step
        box = f'x="{x:.1f}" y="{top}" width="{step-4:.1f}" height="44" rx="4"'
        b += f'<rect {box} fill="{DEEP}"/>'
        if i < lit:
            b += f'<rect class="sg" style="animation-delay:{.2+i*.04:.2f}s" {box} fill="{BLUE}"/>'
        elif i == lit:
            b += f'<rect class="nx" {box} fill="{LAMP}"/>'
    y = top + 82; notes = []
    if done:
        notes.append(("Just finished", done[-1], SKY))
    if todo:
        notes.append(("Up next", todo[0], LAMP))
    for i, (head, (title, c, o), col) in enumerate(notes):
        x = pad if narrow else pad + i * (w - 2 * pad) / 2
        lines = textwrap.wrap(title, 34)[:2]
        b += t(x, y, head, 17, col, "b")
        for j, q in enumerate(lines):
            b += t(x, y + 27 + j * 25, q, 20, "#FFFFFF")
        b += t(x, y + 27 + len(lines) * 25, f"{c} of {c+o} done", 17, PALE)
        if narrow:
            y += 27 + len(lines) * 25 + 40
    h = y - 14 if narrow else y + 27 + 50 + 26
    lab = f"Clientlix progress: {closed} of {total} issues closed, {pct}%. " + ". ".join(f"{a}: {m[0]}" for a, m, _ in notes)
    return svg(w, h, f'<rect width="{w}" height="{h}" rx="14" fill="{NIGHT}"/>' + b, lab.replace("&", "and").replace('"', "").replace("<", ""))


if __name__ == "__main__":
    login, token = os.environ["LOGIN"], os.environ["GH_TOKEN"]
    days, per_year = fetch(login, token)
    save(OUT, "streak", lambda n: draw(days, n))
    save(OUT, "years", lambda n: years(per_year, n))
    issues = fetch_issues(login, token)
    print("Clientlix issues:", issues)
    save(OUT, "progress", lambda n: progress(*issues, n))
