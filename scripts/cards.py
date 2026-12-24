"""Project cards. Each one draws what the project does."""
import math
import random
from kit import save_auto, svg, text

W, H = 400, 248


def frame(t, title, lines, art, css="", mono=True):
    body = (f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="10" fill="{t["panel"]}" stroke="{t["edge"]}" stroke-width="1.5"/>'
            f"{art}" + text(22, 180, title, 20, t["text"], 650)
            + "".join(text(22, 204 + 20 * i, l, 14.5, t["sub"]) for i, l in enumerate(lines)))
    return svg(W, H, f"{title}: {' '.join(lines)}", body, css, mono=mono)


def hipep(t):
    # Tokens per second at a 35k-token prompt, from docs/BENCHMARKS.md in the repo.
    rows = [("hipep-server", 36.7, t["signal"]), ("llama.cpp Vulkan", 28.2, t["sub"]), ("Strata", 22.6, t["sub"])]
    art, css = "", ("@keyframes fill{0%{stroke-dashoffset:var(--l)}var{}100%{stroke-dashoffset:0}}").replace("var{}", "")
    for i, (name, v, c) in enumerate(rows):
        y, wide, secs = 34 + i * 39, v * 6.4, 110 / v
        art += (text(22, y, name, 13, t["text"] if i == 0 else t["sub"], 600 if i == 0 else 400)
                + f'<path d="M22 {y + 14}h{36.7 * 6.4:.0f}" stroke="{t["faint"]}" stroke-width="9" stroke-dasharray="7 3"/>'
                + f'<clipPath id="c{i}"><rect x="22" y="{y + 8}" height="12" width="{wide:.0f}" class="g" '
                  f'style="animation:grow {secs:.1f}s steps({int(wide / 10)}) 1"/></clipPath>'
                + f'<path clip-path="url(#c{i})" d="M22 {y + 14}h{36.7 * 6.4:.0f}" stroke="{c}" stroke-width="9" stroke-dasharray="7 3"/>'
                + text(276, y + 19, f"{v}", 17, t["text"] if i == 0 else t["sub"], 600, cls="m")
                + (text(325, y + 19, "tok/s", 13, t["sub"]) if i == 0 else ""))
    css = "@keyframes grow{from{width:0}}"
    return frame(t, "hipep-server", ["Runs a 35B model on an AMD laptop, 512k context.", "Speaks the OpenAI and Anthropic APIs."], art, css)


def hawk(t):
    rnd, art, flaws = random.Random(9), "", {(2, 1), (5, 3), (8, 0), (11, 2), (13, 4), (16, 1)}
    css = ("@keyframes sweep{0%{transform:translateX(0)}70%,100%{transform:translateX(356px)}}"
           "@keyframes hit{0%{opacity:0;transform:scale(3)}4%,96%{opacity:1;transform:scale(1)}100%{opacity:0}}"
           ".h{animation:hit 7s infinite both;transform-box:fill-box;transform-origin:center}")
    for c in range(18):
        for r in range(5):
            x, y = 30 + c * 20, 28 + r * 20
            if (c, r) in flaws:
                art += (f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" rx="2" fill="{t["signal"]}" class="h" '
                        f'style="animation-delay:{(x - 22) / 356 * 4.9:.2f}s"/>')
            else:
                art += f'<circle cx="{x}" cy="{y}" r="{rnd.choice((2.5, 2.5, 3.5))}" fill="{t["faint"]}"/>'
    art += (f'<path d="M22 16V120" stroke="{t["signal"]}" stroke-width="2" opacity=".8" '
            f'style="animation:sweep 7s linear infinite"/>'
            + text(22, 146, "6 of 6 planted flaws proven in about 15 s", 13, t["sub"]))
    return frame(t, "HAWK", ["Attacks a travel API after each deploy, proves what", "broke, and retests the fix. Python agents, Go gateway."], art, css)


def fed(t):
    css = ("@keyframes a{0%,8%{opacity:0;transform:translateY(8px)}14%,94%{opacity:1;transform:none}100%{opacity:0}}"
           "@keyframes b{0%,32%{opacity:0;transform:translateY(8px)}38%,94%{opacity:1;transform:none}100%{opacity:0}}"
           "@keyframes dot{0%,16%{opacity:0}18%,30%{opacity:1}32%,100%{opacity:0}}")
    f = t["faint"]
    art = (f'<path d="M22 152V34a10 10 0 0 1 10-10H368a10 10 0 0 1 10 10V152" fill="none" stroke="{f}" stroke-width="2"/>'
           f'<path d="M22 48H378" stroke="{f}" stroke-width="2"/>'
           f'<g fill="{f}"><circle cx="36" cy="36" r="3.5"/><circle cx="48" cy="36" r="3.5"/><circle cx="60" cy="36" r="3.5"/>'
           f'<rect x="38" y="66" width="118" height="13" rx="3"/><rect x="38" y="86" width="84" height="13" rx="3"/>'
           f'<rect x="38" y="114" width="36" height="38" rx="4"/><rect x="82" y="114" width="36" height="38" rx="4"/><rect x="126" y="114" width="36" height="38" rx="4"/></g>'
           + text(78, 40.5, "fedkiit.com", 12, t["sub"])
           + f'<g style="animation:a 8s infinite both"><rect x="222" y="60" width="142" height="28" rx="8" fill="{t["tape"]}"/>'
           + text(293, 78.5, "What's on this week?", 13, t["panel"], 500, "middle") + "</g>"
           + f'<g fill="{t["signal"]}" opacity="0" style="animation:dot 8s infinite"><circle cx="196" cy="112" r="3.5"/><circle cx="208" cy="112" r="3.5"/><circle cx="220" cy="112" r="3.5"/></g>'
           + f'<g style="animation:b 8s infinite both"><rect x="184" y="98" width="164" height="46" rx="8" fill="{t["signal"]}"/>'
           + text(196, 117, "Let me check the live", 13, t["on"], 500) + text(196, 134, "events list for you.", 13, t["on"], 500) + "</g>")
    return frame(t, "FED KIIT", ["The society's site and its FEDRick chatbot, moved to", "Next.js and TypeScript. I'm its top contributor."], art, css, mono=False)


def faktcheck(t):
    css = ("@keyframes m{0%,12%{width:0}14%,36%{width:14px}40%,94%{width:270px}100%{width:0}}"
           "@keyframes one{0%,11%{opacity:.25}13%,94%{opacity:1}100%{opacity:.25}}"
           "@keyframes two{0%,37%{opacity:.25}40%,94%{opacity:1}100%{opacity:.25}}")
    art = (f'<g style="animation:one 8s infinite">' + text(22, 42, "Window lost focus", 15, t["text"], 500) + text(378, 42, "+1", 17, t["sub"], 600, "end", "m") + "</g>"
           f'<path d="M22 56H378" stroke="{t["edge"]}" stroke-width="1.5"/>'
           f'<g style="animation:two 8s infinite">' + text(22, 80, "Phone in the camera frame", 15, t["text"], 500) + text(378, 80, "+25", 17, t["signal"], 600, "end", "m") + "</g>"
           f'<rect x="22" y="104" width="356" height="12" rx="6" fill="{t["faint"]}"/>'
           f'<rect x="22" y="104" width="270" height="12" rx="6" fill="{t["signal"]}" style="animation:m 8s infinite"/>'
           + text(22, 138, "Risk score, kept on the server", 13, t["sub"]))
    return frame(t, "Faktcheck", ["Proctored contests with MCQs, code and forms.", "Weighs each signal instead of counting strikes."], art, css)


def sih(t):
    rnd = random.Random(26152)
    hubs = [(92, 82), (208, 66), (310, 92)]
    nodes, edges = [], []
    for i, (hx, hy) in enumerate(hubs):
        for k in range(9):
            a = k * 2 * math.pi / 9 + rnd.random() * .5
            r = 34 + rnd.random() * 18
            nodes.append((hx + math.cos(a) * r * 1.15, hy + math.sin(a) * r, i))
            edges.append((hx, hy, *nodes[-1][:2], i))
    links = [(*hubs[0], *hubs[1]), (*hubs[1], *hubs[2])]
    css = ("@keyframes p{0%{r:9px;opacity:.7}100%{r:46px;opacity:0}}@keyframes e{0%,100%{opacity:.45}50%{opacity:1}}"
           "@keyframes f{to{stroke-dashoffset:-24}}")
    art = "".join(f'<path d="M{a:.0f} {b:.0f}L{c:.0f} {e:.0f}" stroke="{t["faint"]}" stroke-width="1.5"/>' for a, b, c, e, _ in edges)
    art += "".join(f'<path d="M{a} {b}L{c} {e}" stroke="{t["signal"]}" stroke-width="2.5" stroke-dasharray="6 6" style="animation:f 1.2s linear infinite"/>' for a, b, c, e in links)
    art += "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice((3, 4, 5))}" fill="{t["sub"]}" style="animation:e {2.4 + i * .7:.1f}s {rnd.random() * 2:.1f}s infinite"/>' for x, y, i in nodes)
    art += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{t["signal"]}" stroke-width="2" opacity="0" style="animation:p 3s {i}s infinite"/>'
                   f'<circle cx="{x}" cy="{y}" r="9" fill="{t["signal"]}"/>' for i, (x, y) in enumerate(hubs))
    return frame(t, "Audience intelligence", ["Finds sentiment, trends and influence networks in", "social posts. For Smart India Hackathon 2026."], art, css, mono=False)


def bhoomi(t):
    rnd = random.Random(4)
    css = ("@keyframes v{0%,100%{transform:scaleY(.25)}50%{transform:scaleY(1)}}.v{transform-box:fill-box;transform-origin:center;animation:v 1s infinite}"
           "@keyframes up{0%,20%{transform:scaleY(0)}34%,94%{transform:scaleY(1)}100%{transform:scaleY(0)}}.u{transform-box:fill-box;transform-origin:bottom;animation:up 7s infinite both}"
           "@keyframes tick{0%,36%{opacity:0}40%,94%{opacity:1}100%{opacity:0}}")
    art = ""
    for i in range(17):
        h = 14 + 44 * abs(math.sin(i * .62)) * (.6 + rnd.random() * .4)
        art += (f'<rect class="v" x="{24 + i * 9}" y="{62 - h / 2:.0f}" width="5" height="{h:.0f}" rx="2.5" fill="{t["signal"]}" '
                f'style="animation-duration:{.8 + rnd.random() * .7:.2f}s;animation-delay:-{rnd.random():.2f}s"/>')
    art += text(22, 122, "Where should I sell", 14, t["text"], 500) + text(22, 140, "my paddy today?", 14, t["text"], 500)
    for i, (h, best) in enumerate([(52, 0), (74, 0), (100, 1), (62, 0)]):
        art += (f'<rect class="u" x="{218 + i * 41}" y="{140 - h}" width="31" height="{h}" rx="4" fill="{t["ok"] if best else t["faint"]}" '
                f'style="animation-delay:{i * .12:.2f}s"/>')
    art += f'<path d="M308 28l6 6 11-12" fill="none" stroke="{t["ok"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="animation:tick 7s infinite"/>'
    return frame(t, "BhoomiIQ", ["Farmers ask by voice, in Hindi or English, where a", "crop sells best. Team project, Flutter and FastAPI."], art, css, mono=False)


def key(way):
    """An arrow key for the maze game."""
    turn = dict(right=0, down=90, left=180, up=270)[way]

    def draw(t):
        body = (f'<rect x="1" y="1" width="148" height="50" rx="9" fill="{t["panel"]}" stroke="{t["edge"]}" stroke-width="2"/>'
                f'<path d="M-10 0H9M2-7L9 0L2 7" transform="translate(40 26) rotate({turn})" fill="none" stroke="{t["signal"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
                + text(66, 32.5, way.title(), 18, t["text"], 600))
        return svg(150, 52, f"Drive {way}", body)
    return draw


if __name__ == "__main__":
    for way in ("up", "down", "left", "right"):
        save_auto(f"key-{way}", key(way))
    for name, fn in dict(hipep=hipep, hawk=hawk, fedkiit=fed, faktcheck=faktcheck, sih=sih, bhoomi=bhoomi).items():
        save_auto(f"card-{name}", fn)
