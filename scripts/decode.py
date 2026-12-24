"""Bio, written the way a model with speculative decoding writes: draft a few tokens, keep the right ones."""
from kit import save, svg, text

W, H, SIZE, CW, LEFT = 840, 206, 28, 16.8, 26
LOOP = 15.0
# Rounds of drafted tokens. "x>y" means x was drafted, rejected, and replaced by y. "|" starts a new line.
ROUNDS = [
    ["I", " build", " products", " people"],
    [" use", ",", " train", " models", ","],
    ["|and", " got", " a", " 35", "B"],
    [" LLM", " to", " write", " 37"],
    ["|tokens", " a", " second", " on"],
    [" a", " server> laptop", "."],
]


def draw(t):
    x, y, out, css, clock = LEFT, 46, [], "", 0.5
    n = 0

    def pct(s):
        return f"{100 * s / LOOP:.2f}%"

    for tokens in ROUNDS:
        draft, check = clock, clock + 0.5
        for k, tok in enumerate(tokens):
            if tok.startswith("|"):
                x, y, tok = LEFT, y + 44, tok[1:]
            wrong, _, right = tok.partition(">")
            tok = right or tok
            shown, seen = draft + k * .06, check + k * .1
            pad = len(tok) - len(tok.lstrip())
            tx, wide = x + pad * CW, len(tok.strip()) * CW
            if right:
                bad = wrong.strip()
                bw = len(bad) * CW
                css += (f"@keyframes b{n}{{0%,{pct(shown)}{{opacity:0}}{pct(shown + .1)},{pct(seen + 1.1)}{{opacity:1}}"
                        f"{pct(seen + 1.3)},100%{{opacity:0}}}}"
                        f"@keyframes s{n}{{0%,{pct(seen)}{{stroke-dashoffset:{bw:.0f}}}{pct(seen + .25)},100%{{stroke-dashoffset:0}}}}")
                out.append(f'<g opacity="0" style="animation:b{n} {LOOP}s linear infinite">'
                           + text(tx, y, bad, SIZE, t["signal"], 500, cls="m")
                           + f'<path d="M{tx:.1f} {y - 9}h{bw:.1f}" stroke="{t["signal"]}" stroke-width="2.5" '
                             f'stroke-dasharray="{bw:.0f}" style="animation:s{n} {LOOP}s linear infinite"/></g>')
                shown, seen = seen + 1.3, seen + 1.5
                clock += 1.5
            elif tokens[k - 1].count(">") and k:
                shown, seen = clock + .7, clock + .9
            css += (f"@keyframes t{n}{{0%,{pct(shown)}{{opacity:0}}{pct(shown + .05)},{pct(seen)}{{opacity:.38}}"
                    f"{pct(seen + .12)},97%{{opacity:1}}100%{{opacity:0}}}}"
                    f"@keyframes u{n}{{0%,{pct(seen)}{{opacity:0}}{pct(seen + .1)}{{opacity:1}}{pct(seen + .8)},100%{{opacity:0}}}}")
            mark = t["signal"] if tok.strip() in ("37", "laptop") else t["text"]
            out.append(f'<g style="animation:t{n} {LOOP}s linear infinite">{text(tx, y, tok.strip(), SIZE, mark, 500, cls="m")}</g>'
                       f'<path d="M{tx:.1f} {y + 8}h{wide:.1f}" stroke="{t["ok"]}" stroke-width="2.5" opacity="0" '
                       f'style="animation:u{n} {LOOP}s linear infinite"/>')
            x += len(tok) * CW
            n += 1
        clock += 1.15
    note = ("Drafted in groups, checked in one pass, wrong guesses thrown out. "
            "That is speculative decoding.")
    out.append(text(LEFT, 184, note, 15, t["sub"]))
    return svg(W, H, "I build products people use, train models, and got a 35B LLM to write 37 tokens a second on a laptop.",
               "".join(out), css, mono=True)


if __name__ == "__main__":
    save("decode", draw)
