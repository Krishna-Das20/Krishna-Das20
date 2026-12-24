"""Header: the name as a taped competition track, driven by the line follower."""
import math
import re
from kit import d, drive, fillet, robot, save, svg, text

W, H = 840, 296
CAP, LW, GAP, SPACE, TOP = 112, 60, 25, 58, 58
BASE = TOP + CAP


def arc(cx, cy, rx, ry, a0, a1, n=14):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


# One continuous line per letter, in cap-height units with y up. Each starts where the last one can reach.
C, w = CAP, LW
LETTERS = {
    "K": [(0, 0), (0, C), (0, .4 * C), (w, C), (.3 * w, .58 * C), (w, 0)],
    "R": [(0, 0), (0, C), *arc(.5 * w, .73 * C, .5 * w, .27 * C, 90, -90), (0, .46 * C), (.45 * w, .46 * C), (w, 0)],
    "I": [(0, 0), (0, C), (0, 0)],
    "S": [*arc(.5 * w, .27 * C, .5 * w, .27 * C, 205, 360 + 90),
          *arc(.5 * w, .77 * C, .5 * w, .23 * C, 270, 270 - 245)],
    "H": [(0, C), (0, 0), (0, .5 * C), (w, .5 * C), (w, C), (w, 0)],
    "N": [(0, 0), (0, C), (w, 0), (w, C), (w, 0)],
    "A": [(0, 0), (0, .36 * C), (w, .36 * C), (w, C - w / 2), *arc(.5 * w, C - w / 2, .5 * w, .5 * w, 0, 180),
          (0, .36 * C), (w, .36 * C), (w, 0)],
    "D": [(0, 0), (0, C), (.3 * w, C), *arc(.3 * w, .5 * C, .7 * w, .5 * C, 90, -90), (0, 0), (.3 * w, 0)],
}


def layout():
    x, glyphs = 26, []
    for ch in "KRISHNA DAS":
        if ch == " ":
            x += SPACE - GAP
            continue
        glyphs.append([(x + px, BASE - py) for px, py in LETTERS[ch]])
        x += (0 if ch == "I" else LW) + GAP
    return glyphs


def draw(t):
    glyphs = layout()
    lead_in = [(-60, BASE), glyphs[0][0]]
    end = glyphs[-1][-1]
    lead_out = [end, (end[0] + 4, TOP + 30), (W + 70, TOP + 30)]
    route, links = lead_in[:1], [lead_in]
    for i, g in enumerate(glyphs):
        route += g
        links.append([g[-1], glyphs[i + 1][0]] if i + 1 < len(glyphs) else lead_out)
    route = [p for i, p in enumerate(route + lead_out[1:]) if i == 0 or math.dist(p, (route + lead_out[1:])[i - 1]) > .01]
    path = fillet(route, 9)
    move, trail, n, total = drive(path, "go", step=9)
    secs = n * 9 / 235
    tape = "".join(f'<path d="{d(g)}"/>' for g in glyphs)
    thin = "".join(f'<path d="{d(l)}"/>' for l in links)
    glow = "".join(f'<path class="tr" d="{d(path)}" stroke-width="{sw + 9}" stroke-dasharray="{ln} {total + 400:.0f}" '
                   f'style="animation-name:go{i}" opacity="{op}"/>' for i, (ln, sw, op) in enumerate([(230, 15, .35), (130, 15, .55), (60, 15, 1)]))
    # Each trail layer starts `ln` behind the robot, so they all end under it.
    tcss = ""
    for i, ln in enumerate((230, 130, 60)):
        body = trail.split("{", 1)[1]
        tcss += f"@keyframes go{i}{{" + re.sub(r"dashoffset:(-?[\d.]+)", lambda m: f"dashoffset:{float(m[1]) + ln:.1f}", body)
    css = (f"{move}{tcss}.bot{{animation:go {secs:.1f}s linear infinite}}"
           f".tr{{animation:go0 {secs:.1f}s linear infinite;stroke-dashoffset:{total + 300:.0f}}}")
    rest = f"transform:translate({W - 44}px,{TOP + 30}px)"
    body = (f'<g fill="none" stroke="{t["faint"]}" stroke-width="3" stroke-dasharray="7 7">{thin}</g>'
            f'<g fill="none" stroke="{t["tape"]}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round">{tape}</g>'
            f'<mask id="k" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><g fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round">{tape}</g></mask>'
            f'<g mask="url(#k)" fill="none" stroke="{t["signal"]}" stroke-linejoin="round">{glow}</g>'
            f'<g class="bot" style="{rest}">{robot(t, 1.05)}</g>'
            + text(26, 232, "CSE (AI & ML) at KIIT, Bhubaneswar", 19, t["text"], 600)
            + text(26, 259, "Tech Director at FED KIIT, leading a team of 20", 17, t["sub"])
            + text(814, 232, "Top 400 teams", 19, t["text"], 600, "end")
            + text(814, 259, "Adobe University Hackathon 2026", 17, t["sub"], anchor="end"))
    return svg(W, H, "Krishna Das. A line-following robot drives along the letters of the name.", body, css)


if __name__ == "__main__":
    save("hero", draw)
