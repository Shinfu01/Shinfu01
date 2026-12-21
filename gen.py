"""Draws the profile SVGs. `python gen.py` needs GITHUB_TOKEN for the graph."""
import datetime as dt
import json
import os
import urllib.request
from html import escape

USER = "Shinfu01"
BG, EDGE, INK, MUTED, BLUE = "#0d1117", "#30363d", "#e6edf3", "#8b949e", "#3987e5"
CW = 8.4  # monospace advance at 14px; textLength pins it so ASCII stays aligned


def text(x, y, s, fill=INK, size=14, extra=""):
    width = len(s) * CW * size / 14
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" textLength="{width:.1f}" '
            f'xml:space="preserve" {extra}>{escape(s)}</text>')


def svg(w, h, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">'
            f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{BG}" stroke="{EDGE}"/>{body}</svg>\n')


def hero():
    art = [
        r" ____  _   _    _  __        ___   _ ",
        r"/ ___|| | | |  / \ \ \      / / \ | |",
        r"\___ \| |_| | / _ \ \ \ /\ / /|  \| |",
        r" ___) |  _  |/ ___ \ \ V  V / | |\  |",
        r"|____/|_| |_/_/   \_\ \_/\_/  |_| \_|",
    ]
    x = (800 - len(art[0]) * CW) / 2
    body = "".join(f'<g class="in" style="animation-delay:{i * .15:.2f}s">{text(x, 40 + i * 18, a, BLUE)}</g>'
                   for i, a in enumerate(art))
    tag = "> web apps & custom systems. clean. concise. simple."
    tx = (800 - len(tag) * CW) / 2
    # the cover rect shrinks rightwards one character at a time: a typing effect
    body += (text(tx, 156, tag)
             + f'<rect class="type" x="{tx}" y="142" width="{len(tag) * CW:.1f}" height="20" fill="{BG}"/>'
             + f'<rect class="cur" x="{tx + len(tag) * CW + 4:.1f}" y="143" width="8" height="16" fill="{BLUE}"/>')
    # resting state: cover shrunk to nothing, so reduced motion shows the whole line
    css = (".in{animation:in .4s ease-out both}@keyframes in{from{opacity:0}}"
           f".type{{transform:scaleX(0);transform-origin:{tx + len(tag) * CW:.1f}px 0;"
           f"animation:type 2.6s steps({len(tag)}) .9s both}}"
           "@keyframes type{from{transform:scaleX(1)}}"
           ".cur{animation:blink 1s step-end infinite}@keyframes blink{50%{opacity:0}}")
    return svg(800, 184, "Shawn: web apps and custom systems. Clean, concise, simple.", body, css)


INTERESTS = [
    ("AI", "building with it, and watching where it goes", .35, [
        ["  o---o   ", "   \\ / \\  ", "    O   o ", "   / \\ /  ", "  o---o   "],
        ["  O---o   ", "   \\ / \\  ", "    o   o ", "   / \\ /  ", "  O---o   "],
        ["  o---O   ", "   \\ / \\  ", "    o   o ", "   / \\ /  ", "  o---O   "],
        ["  o---o   ", "   \\ / \\  ", "    o   O ", "   / \\ /  ", "  o---o   "]]),
    ("History & Documentaries", "one more episode, then i sleep", .6, [
        [" _______ ", " \\:::::/ ", "  \\:::/  ", "  /   \\  ", " /_____\\ "],
        [" _______ ", " \\ ::: / ", "  \\ : /  ", "  / : \\  ", " /__:__\\ "],
        [" _______ ", " \\     / ", "  \\ : /  ", "  / : \\  ", " /:::::\\ "],
        [" _______ ", " \\     / ", "  \\   /  ", "  /:::\\  ", " /:::::\\ "]]),
    ("Math", "the good part is when it finally clicks", .25, [
        [" e^(i*pi) + 1 = 0 ", "                  ", " .-.     .-.      ", "/   \\   /   \\     ", "     '-'     '-'  "],
        [" e^(i*pi) + 1 = 0 ", "                  ", "    .-.     .-.   ", "\\  /   \\   /   \\  ", " '-'     '-'      "],
        [" e^(i*pi) + 1 = 0 ", "                  ", "       .-.     .-.", "\\     /   \\   /   ", " '-.-'     '-'    "],
        [" e^(i*pi) + 1 = 0 ", "                  ", " .       .-.      ", "  \\     /   \\   / ", "   '-.-'     '-'  "]]),
    ("Programming", "it works on my machine", .5, [
        ["$ git commit     ", "$ _              "],
        ["$ git commit     ", "$ npm            "],
        ["$ git commit     ", "$ npm run        "],
        ["$ git commit     ", "$ npm run dev_   "],
        ["$ git commit     ", "$ npm run dev    ", "  ready.         "]]),
    ("Pokemon", "gotta catch 'em all, still trying", .3, [
        ["   _____   ", " /       \\ ", "|---(O)---|", " \\ _____ / ", "           "],
        ["    _____  ", "  /      / ", " /--(O)--/ ", " \\_____ /  ", "           "],
        ["   _____   ", " /       \\ ", "|---(O)---|", " \\ _____ / ", "           "],
        ["  _____    ", " \\      \\  ", "  \\--(O)--\\", "   \\ _____/", "           "],
        ["   _____   ", " /       \\ ", "|---(*)---|", " \\ _____ / ", "  caught!  "]]),
]


def interests():
    body, css = "", ""
    for row, (name, line, step, frames) in enumerate(INTERESTS):
        top, n = row * 110, len(frames)
        if row:
            body += f'<path d="M24 {top}H776" stroke="{EDGE}"/>'
        body += text(32, top + 50, f"0{row + 1}", BLUE) + text(72, top + 50, name, INK, 18)
        body += text(72, top + 76, line, MUTED)
        for i, frame in enumerate(frames):
            art = "".join(text(560, top + 26 + j * 17, a, BLUE) for j, a in enumerate(frame))
            body += (f'<g class="r{row}" opacity="{int(i == 0)}" '
                     f'style="animation-delay:{i * step - n * step:.2f}s">{art}</g>')
        # each frame shows for 1/n of the loop
        css += (f"@keyframes k{row}{{0%{{opacity:1}}{100 / n:.3f}%,100%{{opacity:0}}}}"
                f".r{row}{{animation:k{row} {n * step:.2f}s step-end infinite}}")
    label = "Interests: " + ", ".join(i[0] for i in INTERESTS)
    return svg(800, 110 * len(INTERESTS), label, body, css)


def graph(days):
    """days: [(date, count)] from Jan 1 to today."""
    counts = [c for _, c in days]
    total, peak, year = sum(counts), max(counts), days[0][0].year
    top = max(4, -(-peak // 4) * 4)  # axis max, divisible into 4 ticks
    x0, x1, y0, y1 = 56, 772, 250, 80
    xs = lambda i: x0 + (x1 - x0) * i / max(1, len(days) - 1)
    ys = lambda v: y0 - (y0 - y1) * v / top
    body = text(24, 34, f"contributions in {year}", INK, 18) + text(24, 58, f"{total:,} so far, updates itself", MUTED, 12)
    for k in range(5):
        v = top * k // 4
        body += f'<path d="M{x0} {ys(v):.1f}H{x1}" stroke="{EDGE}"/>' + text(20, ys(v) + 4, f"{v:>3}", MUTED, 11)
    for i, (d, _) in enumerate(days):
        if d.day == 1:
            body += text(xs(i), 272, d.strftime("%b"), MUTED, 11)
    line = " ".join(f"{'L' if i else 'M'}{xs(i):.1f} {ys(c):.1f}" for i, c in enumerate(counts))
    body += (f'<path d="{line}L{xs(len(days) - 1):.1f} {y0}H{x0}Z" fill="{BLUE}" opacity=".12"/>'
             f'<path class="line" d="{line}" pathLength="1" fill="none" stroke="{BLUE}" stroke-width="2" '
             'stroke-linejoin="round" stroke-linecap="round"/>')
    if peak:
        i = counts.index(peak)
        label = f"peak {peak} on {days[i][0]:%b} {days[i][0].day}"
        body += (f'<circle cx="{xs(i):.1f}" cy="{ys(peak):.1f}" r="4" fill="{BLUE}" stroke="{BG}" stroke-width="2"/>'
                 + text(x1 - len(label) * CW * 12 / 14, 58, label, MUTED, 12))
    css = ".line{stroke-dasharray:1;animation:draw 2.5s ease-out both}@keyframes draw{from{stroke-dashoffset:1}}"
    return svg(800, 290, f"Line graph of daily GitHub contributions in {year}, {total} in total", body, css)


def fetch():
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).date()  # Philippines
    query = """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){
      contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    variables = {"u": USER, "f": f"{today.year}-01-01T00:00:00+08:00", "t": f"{today}T23:59:59+08:00"}
    req = urllib.request.Request(
        "https://api.github.com/graphql", json.dumps({"query": query, "variables": variables}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        raise SystemExit(data["errors"])  # fail the run, keep the last good graph
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(dt.date.fromisoformat(d["date"]), d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    return [(d, c) for d, c in days if d.year == today.year and d <= today]


if __name__ == "__main__":
    days = fetch()
    assert days and days[0][0].month == days[0][0].day == 1, "calendar should start on Jan 1"
    os.makedirs("assets", exist_ok=True)
    for name, content in (("hero", hero()), ("interests", interests()), ("graph", graph(days))):
        with open(f"assets/{name}.svg", "w") as f:
            f.write(content)
    print(len(days), "days,", sum(c for _, c in days), "contributions")
