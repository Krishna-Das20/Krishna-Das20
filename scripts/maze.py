"""The visitor game: a line maze. Each move drives the robot along the tape to the next junction.

  python maze.py init          start maze 1
  python maze.py play IN OUT   apply the open "robot: ..." issues listed in IN, write the replies to OUT

Issue titles and usernames come from strangers. They are only ever compared with fixed patterns,
and never reach a shell.
"""
import json
import random
import re
import sys
from kit import ROOT, d, drive, fillet, robot, save, svg, text

COLS, ROWS, DX, DY, X0, Y0 = 11, 5, 74, 56, 50, 40
W, H = 840, 336
STATE, README = ROOT / "game" / "state.json", ROOT / "README.md"
REPO = "Krishna-Das20/Krishna-Das20"
DIRS = {"up": (0, -1), "right": (1, 0), "down": (0, 1), "left": (-1, 0)}
ANGLE = {"right": 0, "down": 90, "left": 180, "up": 270}
ARROW = {"up": "↑", "right": "→", "down": "↓", "left": "←"}
TURN = {0: "S", 90: "R", 180: "U", 270: "L"}
START, GOAL = (0, 2), (COLS - 1, 2)


def build(number):
    """The maze for this number: the first seed that offers a choice at the start and takes 4 moves or more."""
    for seed in range(number * 7919, number * 7919 + 500):
        edges = grow(seed)
        if len(exits(edges, START)) > 1 and fewest(edges) >= 4:
            break
    return edges


def fewest(edges):
    """The fewest moves from start to finish."""
    level, seen, n = [START], {START}, 0
    while GOAL not in level:
        ends = {roll(edges, at, w)[0][-1] for at in level for w in exits(edges, at)}
        level, n = [e for e in ends if e not in seen], n + 1
        seen |= ends
    return n


def grow(seed):
    """A spanning tree of the grid, so there is exactly one direct route."""
    rnd, edges = random.Random(seed), set()
    first = (rnd.randrange(1, COLS - 1), rnd.randrange(ROWS))
    seen, stack = {first}, [first]
    while stack:
        x, y = stack[-1]
        near = [(x + a, y + b) for a, b in DIRS.values()
                if 0 <= x + a < COLS and 0 <= y + b < ROWS and (x + a, y + b) not in seen]
        if not near or (x, y) == GOAL:
            stack.pop()
            continue
        n = rnd.choice(near)
        edges.add(frozenset(((x, y), n)))
        seen.add(n)
        stack.append(n)
    return edges


def exits(edges, at):
    return {k: (at[0] + v[0], at[1] + v[1]) for k, v in DIRS.items()
            if frozenset((at, (at[0] + v[0], at[1] + v[1]))) in edges}


def roll(edges, at, way):
    """Follow the tape from `at`, round corners, until a junction, a dead end or the finish."""
    path = [at, exits(edges, at)[way]]
    while path[-1] != GOAL:
        go = {k: n for k, n in exits(edges, path[-1]).items() if n != path[-2]}
        if len(go) != 1:
            break
        way, nxt = next(iter(go.items()))
        path.append(nxt)
    return path, way


def shorten(turns):
    """The robot's own rule: a U-turn between two turns means one better turn (LUL becomes S)."""
    value, out = {v: k for k, v in TURN.items()}, []
    for c in turns:
        out.append(c)
        while len(out) > 2 and out[-2] == "U":
            c3, _, c1 = out.pop(), out.pop(), out.pop()
            out.append(TURN[(value[c1] + 180 + value[c3]) % 360])
    return "".join(out)


def fresh(number, solved=()):
    return dict(maze=number, at=list(START), facing="right", turns="", last=[list(START)], by=None,
                version=0, drivers=[], solved=list(solved))


def move(s, way, who):
    """Apply one move and return the reply for the player."""
    edges, at = build(s["maze"]), tuple(s["at"])
    if way not in exits(edges, at):
        return f"There is no tape going {way} from here, so the robot stayed put. The board may have changed since your page loaded. Refresh and try again."
    s["version"] += 1
    path, facing = roll(edges, at, way)
    s["turns"] += TURN[(ANGLE[way] - ANGLE[s["facing"]]) % 360]
    s.update(at=list(path[-1]), facing=facing, last=[list(p) for p in path], by=who)
    s["drivers"] = ([dict(who=who, way=way)] + s["drivers"])[:5]
    if path[-1] != GOAL:
        end = "a dead end" if len(exits(edges, path[-1])) == 1 else "the next junction"
        return f"Done. You drove the robot {way}, to {end}. See the board: https://github.com/Krishna-Das20#drive-the-robot"
    best = shorten(s["turns"])
    s["solved"] = ([dict(maze=s["maze"], who=who, moves=len(s["turns"]), best=len(best))] + s["solved"])[:5]
    number = s["maze"]
    s.update(fresh(number + 1, s["solved"]), version=s["version"], drivers=s["drivers"])
    return f"You drove the robot over the finish and solved maze {number}. A new maze is on the board: https://github.com/Krishna-Das20#drive-the-robot"


def px(p):
    return X0 + p[0] * DX, Y0 + p[1] * DY


def draw(s):
    edges = build(s["maze"])

    def theme(t):
        tape = "".join("<path d='M{} {}L{} {}'/>".format(*px(a), *px(b)) for a, b in sorted(sorted(e) for e in edges))
        gx, gy = px(GOAL)
        x, y = px(s["at"])
        css, trail, bot = "", "", f'<g style="transform:translate({x}px,{y}px) rotate({ANGLE[s["facing"]]}deg)">{robot(t, .92)}</g>'
        if len(s["last"]) > 1:
            pts = fillet([px(p) for p in s["last"]], 12)
            mv, _, n, _ = drive(pts, "mv", step=7)
            secs = max(1.2, n * 7 / 130)
            css = f"{mv}.bot{{animation:mv {secs:.1f}s .8s ease-in-out both}}"
            trail = f'<path d="{d(pts)}" fill="none" stroke="{t["signal"]}" stroke-width="4" stroke-linecap="round" opacity=".75"/>'
            bot = bot.replace("<g style", '<g class="bot" style', 1)
        left = f"Maze {s['maze']}"
        mid = f"Turns so far: {s['turns'][-24:]}" if s["turns"] else "No turns yet. You could make the first."
        body = (f'<g stroke="{t["tape"]}" stroke-width="11" stroke-linecap="round">{tape}</g>{trail}'
                f'<circle cx="{gx}" cy="{gy}" r="20" fill="{t["ok"]}"/><path d="M{gx - 8} {gy}l6 6 11-12" fill="none" stroke="{t["on"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
                f"{bot}" + text(X0 - 6, 316, left, 17, t["text"], 600) + text(X0 + 76, 316, mid, 17, t["sub"])
                + (text(X0 + 746, 316, f"Last driver: {s['by']}", 17, t["sub"], anchor="end") if s["by"] else ""))
        return svg(W, H, f"Line maze {s['maze']}. The robot is at column {s['at'][0] + 1}, row {s['at'][1] + 1}. The finish is on the right.", body, css)

    save("maze", theme)


def section(s):
    ways, v = exits(build(s["maze"]), tuple(s["at"])), s["version"]
    keys = "\n".join(
        f'<a href="https://github.com/{REPO}/issues/new?title=robot%3A+{w}&amp;body=Press+Create+and+the+robot+drives+{w}.+Give+it+about+a+minute%2C+then+refresh+the+profile.">'
        f'<img src="assets/key-{w}.svg" width="150" alt="Drive {w}"></a>'
        for w in ("left", "up", "down", "right") if w in ways)
    out = [f'<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/maze-dark.svg?v={v}">'
           f'<img src="assets/maze-light.svg?v={v}" width="840" alt="Line maze with the robot in it. The finish is the green disc on the right."></picture></p>',
           "", f'<p align="center">{keys}</p>', ""]
    link = lambda w: f"[{w}](https://github.com/{w})"
    if s["drivers"]:
        out += ["Recent drivers: " + ", ".join(f"{link(x['who'])} {ARROW[x['way']]}" for x in s["drivers"]), ""]
    if s["solved"]:
        out += ["Mazes solved: " + ", ".join(
            f"maze {x['maze']} finished by {link(x['who'])} ({x['moves']} turns, {x['best']} at best)" for x in s["solved"]), ""]
    return "\n".join(out)


def publish(s):
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(s, indent=1) + "\n", encoding="utf-8", newline="\n")
    draw(s)
    if README.exists():
        page = README.read_text(encoding="utf-8")
        page = re.sub(r"(<!-- maze:start -->\n).*?(<!-- maze:end -->)", lambda m: m[1] + section(s) + m[2], page, flags=re.S)
        README.write_text(page, encoding="utf-8", newline="\n")


def main():
    if sys.argv[1:] == ["init"]:
        return publish(fresh(1))
    if sys.argv[1:] == ["render"]:
        return publish(json.loads(STATE.read_text(encoding="utf-8")))
    _, _, source, target = sys.argv
    issues = sorted(json.load(open(source, encoding="utf-8")), key=lambda i: i["number"])
    s, replies = json.loads(STATE.read_text(encoding="utf-8")), []
    for i in issues:
        title, who = i["title"].strip().lower(), i["author"]["login"]
        if not title.startswith("robot:"):
            continue
        ask = re.fullmatch(r"robot:\s*(up|down|left|right)", title)
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", who):
            reply = "Sorry, only personal accounts can drive."
        elif not ask:
            reply = "The robot understands four titles: robot: up, robot: down, robot: left and robot: right."
        else:
            reply = move(s, ask[1], who)
        replies.append(dict(number=int(i["number"]), reply=reply))
    if replies:
        publish(s)
    json.dump(replies, open(target, "w", encoding="utf-8"))


if __name__ == "__main__":
    main()
