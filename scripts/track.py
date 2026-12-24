"""Draw the last year of GitHub contributions as a track, and let the robot drive it.

The daily workflow runs this. It needs GITHUB_TOKEN, or a saved calendar file as the first argument.
"""
import datetime
import json
import os
import sys
import urllib.request
from kit import d, drive, robot, save, svg, text

USER = "Krishna-Das20"
W, H, L, R, TOP, BASE = 840, 236, 26, 814, 52, 178
QUERY = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-track"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def smooth(p, n=8):
    """Monotone cubic through the points, so the line never dips below zero."""
    m = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(p, p[1:])]
    g = [m[0]] + [0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(m, m[1:])] + [m[-1]]
    out = [p[0]]
    for (a, b, ga, gb) in zip(p, p[1:], g, g[1:]):
        w = b[0] - a[0]
        for i in range(1, n + 1):
            k = i / n
            y = ((2 * k ** 3 - 3 * k ** 2 + 1) * a[1] + (k ** 3 - 2 * k ** 2 + k) * w * ga
                 + (3 * k ** 2 - 2 * k ** 3) * b[1] + (k ** 3 - k ** 2) * w * gb)
            out.append((a[0] + w * k, y))
    return out


def main():
    data = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else fetch()
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [(w["contributionDays"][0]["date"], sum(x["contributionCount"] for x in w["contributionDays"])) for w in cal["weeks"]]
    top = max(max(n for _, n in weeks), 1)
    pts = [(L + (R - L) * i / (len(weeks) - 1), BASE - (BASE - TOP) * n / top) for i, (_, n) in enumerate(weeks)]
    line = smooth(pts)
    best = max(range(len(weeks)), key=lambda i: weeks[i][1])

    def draw(t):
        move, trail, n, total = drive(line, "run", step=8, smooth=3)
        secs = n * 8 / 120
        css = (f"{move}{trail.replace('stroke-dashoffset:-', 'stroke-dashoffset:-')}"
               f".bot{{animation:run {secs:.1f}s linear infinite}}"
               f"@keyframes lay{{from{{stroke-dashoffset:{total:.0f}}}to{{stroke-dashoffset:0}}}}.lay{{animation:lay {secs:.1f}s linear infinite}}")
        months, seen = "", None
        for i, (day, _) in enumerate(weeks):
            when = datetime.date.fromisoformat(day)
            if when.month != seen and i < len(weeks) - 2:
                if seen is not None:
                    months += text(pts[i][0], BASE + 36, when.strftime("%b"), 14, t["sub"], anchor="middle")
                seen = when.month
        bx, by = pts[best]
        side = "end" if bx > W * .6 else "start"
        when = datetime.date.fromisoformat(weeks[best][0])
        body = (text(L, 28, f"{cal['totalContributions']} contributions in the last year", 19, t["text"], 600)
                + months
                + f'<path d="{d(line)}" fill="none" stroke="{t["faint"]}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
                + f'<path class="lay" d="{d(line)}" fill="none" stroke="{t["tape"]}" stroke-width="7" stroke-linejoin="round" stroke-dasharray="{total:.0f} {total:.0f}"/>'
                + text(bx + (-20 if side == "end" else 20), by + 6, f"{weeks[best][1]} in the week of {when.day} {when:%b}", 14, t["sub"], anchor=side)
                + f'<g class="bot" style="transform:translate({pts[-1][0]:.0f}px,{pts[-1][1]:.0f}px)">{robot(t, .8)}</g>')
        return svg(W, H, f"{cal['totalContributions']} GitHub contributions in the last year, drawn as a track by week", body, css)

    save("track", draw)


if __name__ == "__main__":
    main()
