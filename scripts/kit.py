"""Shared drawing kit for the profile graphics. Standard library only."""
import base64
import html
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES = {
    "dark": dict(tape="#ece9e0", text="#ece9e0", sub="#a3abb6", faint="#343b45", panel="#12161d",
                 edge="#2a313b", signal="#ff5f38", ok="#46bd91", chip="#14171c", wheel="#5b6470", on="#14171c"),
    "light": dict(tape="#17191e", text="#17191e", sub="#535b66", faint="#d0d6dd", panel="#f6f8fa",
                  edge="#d9dee4", signal="#dd4218", ok="#11795a", chip="#17191e", wheel="#8a939e", on="#ffffff"),
}


def _font(name):
    return base64.b64encode((ROOT / "scripts" / f"{name}.woff2").read_bytes()).decode()


def svg(w, h, title, body, css="", mono=False):
    """Wrap a drawing. Text uses embedded Geist, because GitHub blocks web fonts."""
    faces = ("@font-face{font-family:G;font-weight:100 900;src:url(data:font/woff2;base64,%s)}" % _font("geist"))
    if mono:
        faces += ("@font-face{font-family:M;font-weight:100 900;src:url(data:font/woff2;base64,%s)}" % _font("geist-mono"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f"<title>{html.escape(title)}</title><style>{faces}"
            "text{font-family:G,system-ui,sans-serif}.m{font-family:M,ui-monospace,monospace}"
            f"{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>")


def save(name, draw):
    """Write name-dark.svg and name-light.svg. draw(theme) returns an SVG string."""
    ASSETS.mkdir(exist_ok=True)
    for key, theme in THEMES.items():
        (ASSETS / f"{name}-{key}.svg").write_text(draw(theme), encoding="utf-8", newline="\n")


def save_auto(name, draw):
    """Write one name.svg that follows the viewer's light or dark setting.

    GitHub moves a <picture> out of the link around it, so clickable images must be a plain <img>.
    These drawings have their own background, so they stay readable on either page colour.
    """
    ASSETS.mkdir(exist_ok=True)
    rules = {k: "svg{" + "".join(f"--{n}:{c};" for n, c in t.items()) + "}" for k, t in THEMES.items()}
    page = draw({n: f"var(--{n})" for n in THEMES["light"]})
    page = page.replace("<style>", f"<style>{rules['light']}@media (prefers-color-scheme:dark){{{rules['dark']}}}", 1)
    (ASSETS / f"{name}.svg").write_text(page, encoding="utf-8", newline="\n")


def text(x, y, s, size, fill, weight=400, anchor="start", cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{c} {extra}>{html.escape(s)}</text>')


def robot(t, scale=1.0):
    """The competition robot from above, facing right: LF2 board, 2 silicone wheels, 7 IR sensors."""
    s = t["signal"]
    leds = "".join(f'<circle cx="21" cy="{y}" r="1.7" fill="{t["on"] if abs(y) > 5 else "#ffe9a8"}"/>'
                   for y in (-13.5, -9, -4.5, 0, 4.5, 9, 13.5))
    return (f'<g transform="scale({scale:g})">'
            f'<rect x="-15" y="-19" width="17" height="7" rx="2.5" fill="{t["wheel"]}"/>'
            f'<rect x="-15" y="12" width="17" height="7" rx="2.5" fill="{t["wheel"]}"/>'
            f'<path d="M-19-9Q-19-13-15-13H2Q6-13 8-10L17-6V6L8 10Q6 13 2 13H-15Q-19 13-19 9Z" fill="{s}"/>'
            f'<rect x="17" y="-16.5" width="8" height="33" rx="2.5" fill="{s}"/>{leds}'
            f'<rect x="-14" y="-5" width="17" height="10" rx="1.5" fill="{t["chip"]}"/>'
            f'<circle cx="9" cy="0" r="2.2" fill="{t["chip"]}"/></g>')


# ---------- paths ----------

def fillet(points, radius):
    """Round the corners of a polyline. U-turns (retraced tape) stay sharp."""
    out = [points[0]]
    for a, b, c in zip(points, points[1:], points[2:]):
        ux, uy, vx, vy = a[0] - b[0], a[1] - b[1], c[0] - b[0], c[1] - b[1]
        lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
        if lu < 1e-6 or lv < 1e-6:
            continue
        cos = (ux * vx + uy * vy) / (lu * lv)
        r = min(radius, lu / 2, lv / 2)
        if cos > 0.97 or cos < -0.999 or r < 0.5:
            out.append(b)
            continue
        p, q = (b[0] + ux / lu * r, b[1] + uy / lu * r), (b[0] + vx / lv * r, b[1] + vy / lv * r)
        for i in range(7):
            k = i / 6
            out.append(tuple((1 - k) ** 2 * p[n] + 2 * k * (1 - k) * b[n] + k * k * q[n] for n in (0, 1)))
    out.append(points[-1])
    return out


def d(points):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def length(points):
    return sum(math.dist(a, b) for a, b in zip(points, points[1:]))


def drive(points, name, step=9.0, spin=5, smooth=2):
    """Keyframes for a robot that follows `points` at constant speed and pivots at dead ends.

    Returns (css for the robot, css for a trail's dash offset, number of frames, path length).
    """
    # Sample evenly along the path, and keep the true distance so a trail stays under the robot.
    pts, at, run, nxt = [points[0]], [0.0], 0.0, step
    for a, b in zip(points, points[1:]):
        seg = math.dist(a, b)
        while nxt <= run + seg:
            k = (nxt - run) / seg
            pts.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
            at.append(nxt)
            nxt += step
        run += seg
    pts.append(points[-1])
    at.append(run)
    heads, prev = [], None
    for a, b in zip(pts, pts[1:]):
        h = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) if a != b else (prev or 0)
        if prev is not None:
            h = prev + (h - prev + 180) % 360 - 180
        heads.append(h)
        prev = h
    heads.append(heads[-1])
    frames = []
    for i, p in enumerate(pts):
        if i:
            turn = heads[i] - heads[i - 1]
            if abs(turn) > 120:  # dead end: stop and pivot
                frames += [(p, heads[i - 1] + turn * k / spin, at[i]) for k in range(1, spin)]
        frames.append((p, heads[i], at[i]))
    hs = [f[1] for f in frames]
    hs = [sum(hs[max(0, i - smooth):i + smooth + 1]) / len(hs[max(0, i - smooth):i + smooth + 1]) for i in range(len(hs))]
    n = len(frames) - 1
    move = "".join(f"{100 * i / n:.2f}%{{transform:translate({p[0]:.1f}px,{p[1]:.1f}px) rotate({h:.0f}deg)}}"
                   for i, ((p, _, _), h) in enumerate(zip(frames, hs)))
    keep = [i for i in range(n + 1) if i in (0, n) or not math.isclose(
        frames[i + 1][2] - frames[i][2], frames[i][2] - frames[i - 1][2], abs_tol=0.4)]
    trail = "".join(f"{100 * i / n:.2f}%{{stroke-dashoffset:{-frames[i][2]:.1f}}}" for i in keep)
    return f"@keyframes {name}{{{move}}}", f"@keyframes {name}t{{{trail}}}", n, run
