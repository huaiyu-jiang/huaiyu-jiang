"""Profile SVG cards (dark + light). `python scripts/cards.py` writes the static cards into assets/."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

THEMES = {
    "dark": dict(bg="#0d1117", bar="#161b22", panel="#010409", line="#21262d", border="#30363d",
                 text="#e6edf3", sub="#c9d1d9", muted="#7d8590", dim="#484f58",
                 blue="#58a6ff", green="#3fb950", orange="#d29922", purple="#bc8cff", red="#f85149",
                 blue_bg="#0c2d6b", green_bg="#0f2d1a", orange_bg="#2e2108", purple_bg="#271a45", red_bg="#3a1416",
                 track="#21262d"),
    "light": dict(bg="#ffffff", bar="#f6f8fa", panel="#f6f8fa", line="#d8dee4", border="#d0d7de",
                  text="#1f2328", sub="#31373d", muted="#656d76", dim="#8c959f",
                  blue="#0969da", green="#1a7f37", orange="#9a6700", purple="#8250df", red="#cf222e",
                  blue_bg="#ddf4ff", green_bg="#dafbe1", orange_bg="#fff8c5", purple_bg="#fbefff", red_bg="#ffebe9",
                  track="#eaeef2"),
}

STYLE = """
  <defs>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: "JetBrains Mono", "SF Mono", "Fira Code", Consolas, Menlo, monospace; }}
      .k {{ font-size: 12px; fill: {muted}; }}
      .v {{ font-size: 12px; fill: {text}; }}
      .sec {{ font-size: 10px; font-weight: 600; fill: {muted}; letter-spacing: 0.1em; }}
      .idx {{ font-size: 10.5px; font-weight: 600; letter-spacing: 0.08em; }}
      .lbl {{ font-size: 9.5px; fill: {muted}; }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      .cursor {{ animation: blink 1.2s step-end infinite; }}
    </style>
  </defs>
"""


def dot(c):
    return f'<tspan fill="{c["dim"]}"> · </tspan>'


def hero(c):
    W, H = 860, 292
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Dan (Huaiyu Jiang) — LLM inference optimization">', STYLE.format(**c)]
    s.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{c["bg"]}"/>')
    s.append(f'<path d="M 1 12 Q 1 1 12 1 L {W-12} 1 Q {W-1} 1 {W-1} 12 L {W-1} 36 L 1 36 Z" fill="{c["bar"]}"/>')
    s.append(f'<line x1="1" y1="36" x2="{W-1}" y2="36" stroke="{c["border"]}"/>')
    s.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{c["border"]}"/>')
    for i, col in enumerate([c["red"], c["orange"], c["green"]]):
        s.append(f'<circle cx="{22+17*i}" cy="18.5" r="5" fill="{col}" opacity="0.85"/>')
    s.append(f'<text x="430" y="22.5" text-anchor="middle" class="mono" font-size="12" fill="{c["muted"]}">huaiyu-jiang: ~/llm-inference</text>')
    s.append(f'<text x="838" y="22" text-anchor="end" class="mono" font-size="10.5" letter-spacing="0.08em" fill="{c["dim"]}">GPU · TPU · AGENT</text>')

    # left column
    s.append(f'<text x="28" y="68" class="mono" font-size="12.5" fill="{c["muted"]}"><tspan fill="{c["green"]}">$</tspan> whoami</text>')
    s.append(f'<rect x="96" y="57" width="7" height="13" rx="1" fill="{c["green"]}" class="cursor"/>')
    s.append(f'<text x="28" y="106"><tspan class="sans" font-size="25" font-weight="700" letter-spacing="-0.02em" fill="{c["text"]}">Dan (Huaiyu Jiang)</tspan>'
             f'<tspan class="mono" font-size="13" fill="{c["muted"]}" dx="12">/ huaiyu-jiang</tspan></text>')
    s.append(f'<text x="28" y="130" class="sans" font-size="13.5" fill="{c["sub"]}">AI/ML Engineer @ Atlas Cloud{dot(c)}Inference Optimization</text>')
    s.append(f'<line x1="28" y1="147" x2="452" y2="147" stroke="{c["line"]}"/>')
    rows = [
        ("serving", f'<tspan fill="{c["blue"]}">SGLang</tspan>{dot(c)}spec decoding{dot(c)}PD{dot(c)}KV cache'),
        ("kernels", f'CUDA{dot(c)}Triton{dot(c)}<tspan fill="{c["orange"]}">Pallas (TPU)</tspan>'),
        ("models", f'LLM{dot(c)}image/video gen{dot(c)}digital human'),
    ]
    for i, (k, v) in enumerate(rows):
        y = 172 + 24 * i
        s.append(f'<text x="28" y="{y}" class="mono k">{k}</text><text x="102" y="{y}" class="mono v">{v}</text>')

    s.extend(spec_panel(c))
    # background strip
    s.append(f'<line x1="28" y1="252" x2="832" y2="252" stroke="{c["line"]}"/>')
    s.append(f'<text x="28" y="275" class="mono k">edu</text><text x="72" y="275" class="mono v">M.S. Columbia{dot(c)}B.S. UC Davis</text>')
    s.append(f'<text x="360" y="275" class="mono k">prev</text><text x="408" y="275" class="mono v">investment research @ Lucy Labs{dot(c)}Acadian Asset Mgmt</text>')
    s.append('</svg>')
    return "\n".join(s)


SPEC_T = 8.0  # seconds per animation loop


def spec_panel(c):
    """Animated speculative decoding panel: draft x4, one parallel target pass, commit 4 tokens."""
    T, eps = SPEC_T, 0.15
    css, out, n = [], [], [0]

    def pct(t):
        return f"{100 * t / T:.2f}%"

    def anim(el, start, end, final=False):
        """Wrap el so it is visible from start to end (seconds) in each loop."""
        n[0] += 1
        k = f"sp{n[0]}"
        css.append(f"@keyframes {k} {{ 0%, {pct(max(start - eps, 0))} {{ opacity: 0; }} "
                   f"{pct(start)}, {pct(end)} {{ opacity: 1; }} {pct(min(end + eps, T))}, 100% {{ opacity: 0; }} }}")
        css.append(f".{k} {{ opacity: 0; animation: {k} {T}s linear infinite; }}")
        if final:
            css.append(f"@media (prefers-reduced-motion: reduce) {{ .{k} {{ animation: none; opacity: 1; }} }}")
        else:
            css.append(f"@media (prefers-reduced-motion: reduce) {{ .{k} {{ animation: none; opacity: 0; }} }}")
        out.append(f'<g class="{k}">{el}</g>')

    def box(x, y, word, fg, bg, w=39, dash=False, strike=False):
        d = ' stroke-dasharray="3 2.5"' if dash else ""
        t = (f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="4" fill="{bg}" stroke="{fg}" stroke-width="1.1"{d}/>'
             f'<text x="{x + w / 2}" y="{y + 13.5}" text-anchor="middle" class="mono" font-size="10.5" font-weight="600" fill="{fg}">{word}</text>')
        if strike:
            t += f'<line x1="{x + 8}" y1="{y + 10}" x2="{x + w - 8}" y2="{y + 10}" stroke="{fg}" stroke-width="1.3"/>'
        return t

    sx = [556 + 44 * i for i in range(6)]
    Y_OUT, Y_DR, Y_TG = 82, 114, 146
    END = 7.4
    s = [f'<rect x="474" y="50" width="362" height="186" rx="8" fill="{c["panel"]}" stroke="{c["line"]}"/>',
         f'<text x="490" y="70" class="mono sec">SPECULATIVE DECODING</text>']
    for y, lbl in [(Y_OUT, "OUTPUT"), (Y_DR, "DRAFT"), (Y_TG, "TARGET")]:
        s.append(f'<text x="490" y="{y + 13.5}" class="mono lbl" letter-spacing="0.04em">{lbl}</text>')
    # prompt tokens already in the output, empty slots
    for i, w in enumerate(["The", "cat"]):
        s.append(box(sx[i], Y_OUT, w, c["sub"], c["bar"]))
    for i in range(2, 6):
        s.append(f'<rect x="{sx[i]}" y="{Y_OUT}" width="39" height="20" rx="4" fill="none" stroke="{c["line"]}"/>')
        s.append(f'<rect x="{sx[i]}" y="{Y_DR}" width="39" height="20" rx="4" fill="none" stroke="{c["line"]}" stroke-dasharray="3 2.5"/>')

    # phase caption (top right)
    phases = [(0.0, 2.3, "1 / DRAFT ×4", c["blue"]), (2.3, 4.6, "2 / VERIFY ×1", c["orange"]),
              (4.6, END, "3 / COMMIT +4", c["green"])]
    for i, (a, b, txt, col) in enumerate(phases):
        anim(f'<text x="820" y="70" text-anchor="end" class="mono sec" fill="{col}">{txt}</text>',
             a + (0.0 if i == 0 else 0.0), b, final=(i == 2))

    drafts = ["sat", "on", "the", "mat"]
    # 1. draft model proposes tokens one at a time
    for k, w in enumerate(drafts):
        t0 = 0.3 + 0.45 * k
        anim(box(sx[2 + k], Y_DR, w, c["blue"], c["blue_bg"]), t0, 3.0 + 0.25 * k)
    # 2. one target forward pass over all 4 positions
    x0, x1 = sx[2], sx[5] + 39
    anim(f'<rect x="{x0}" y="{Y_TG}" width="{x1 - x0}" height="20" rx="4" fill="{c["orange_bg"]}" stroke="{c["orange"]}" stroke-width="1.1"/>'
         f'<text x="{(x0 + x1) / 2}" y="{Y_TG + 13.5}" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{c["orange"]}">verify 4 in 1 pass</text>'
         + "".join(f'<line x1="{sx[2 + k] + 19.5}" y1="{Y_DR + 20}" x2="{sx[2 + k] + 19.5}" y2="{Y_TG}" stroke="{c["orange"]}" stroke-width="1.1" stroke-dasharray="2 2"/>' for k in range(4)),
         2.3, 2.95)
    # verdicts: accept first 3, reject 4th and resample
    for k in range(4):
        t0 = 3.0 + 0.25 * k
        if k < 3:
            anim(box(sx[2 + k], Y_DR, drafts[k], c["green"], c["green_bg"]), t0, END, final=True)
            anim(box(sx[2 + k], Y_TG, "✓", c["green"], c["green_bg"]), t0, END, final=True)
        else:
            anim(box(sx[5], Y_DR, "mat", c["red"], c["red_bg"], strike=True), t0, END, final=True)
            anim(box(sx[5], Y_TG, "rug", c["purple"], c["purple_bg"]), t0 + 0.3, END, final=True)
    # 3. commit to output
    for k, w in enumerate(["sat", "on", "the", "rug"]):
        fg, bg = (c["green"], c["green_bg"]) if k < 3 else (c["purple"], c["purple_bg"])
        anim(box(sx[2 + k], Y_OUT, w, fg, bg), 4.6 + 0.15 * k, END, final=True)

    s.append(f'<line x1="490" y1="180" x2="820" y2="180" stroke="{c["line"]}"/>')
    s.append(f'<text x="490" y="199" class="mono" font-size="9.5" fill="{c["muted"]}">accept <tspan fill="{c["green"]}">min(1, p/q)</tspan> · else resample <tspan fill="{c["purple"]}">norm(max(0, p−q))</tspan></text>')
    s.append(f'<text x="490" y="219" class="mono" font-size="9.5" fill="{c["muted"]}">1 target pass → 4 tokens · <tspan fill="{c["blue"]}">num_steps</tspan> ← EMA(accept_len)</text>')
    return [f'<style>{" ".join(css)}</style>'] + s + out


def card_frame(c, W, H, label, color, right, aria):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{aria}">',
         STYLE.format(**c),
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{c["bg"]}" stroke="{c["border"]}"/>',
         f'<circle cx="24" cy="25" r="4" fill="{color}"/>',
         f'<text x="36" y="29" class="mono idx" fill="{color}">{label}</text>',
         right,
         f'<line x1="20" y1="42" x2="{W-20}" y2="42" stroke="{c["line"]}"/>']
    return s


def hbar(c, x, y, w, frac, col, h=6):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c["track"]}"/>'
            f'<rect x="{x}" y="{y}" width="{w*frac:.1f}" height="{h}" rx="{h/2}" fill="{col}"/>')


def pd_panel(c):
    """Animated PD disaggregation mini-diagram for card 01 (inside the 20,126 384x62 panel)."""
    T = 2.4
    s = [f'<style>'
         f'@keyframes kvx {{ 0% {{ transform: translateX(0); opacity: 0; }} 12% {{ opacity: 1; }} '
         f'88% {{ opacity: 1; }} 100% {{ transform: translateX(150px); opacity: 0; }} }}'
         f'.kv {{ animation: kvx {T}s linear infinite; }}'
         f'.kv1 {{ animation-delay: -{T / 3:.2f}s; }} .kv2 {{ animation-delay: -{2 * T / 3:.2f}s; }}'
         f'@keyframes tok {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 1; }} }}'
         f'.tk {{ animation: tok 1.2s ease-in-out infinite; }} .tk1 {{ animation-delay: .3s; }} .tk2 {{ animation-delay: .6s; }}'
         f'@media (prefers-reduced-motion: reduce) {{ .kv, .tk {{ animation: none; opacity: 1; }} '
         f'.kv1 {{ transform: translateX(50px); }} .kv2 {{ transform: translateX(100px); }} }}'
         f'</style>',
         f'<text x="32" y="141" class="mono lbl">PD DISAGGREGATION</text>',
         f'<text x="392" y="141" text-anchor="end" class="mono lbl">prefill → <tspan fill="{c["green"]}">KV cache</tspan> → decode</text>']
    y, h = 151, 26
    # prefill node: one long prompt, compute-bound
    s.append(f'<rect x="32" y="{y}" width="96" height="{h}" rx="6" fill="{c["orange_bg"]}" stroke="{c["orange"]}" stroke-width="1.15"/>')
    s.append(f'<text x="80" y="{y + 11}" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{c["orange"]}">PREFILL</text>')
    s.append(f'<text x="80" y="{y + 22}" text-anchor="middle" class="mono" font-size="8.5" fill="{c["muted"]}">compute-bound</text>')
    # decode node: batched token generation, memory-bound
    s.append(f'<rect x="296" y="{y}" width="96" height="{h}" rx="6" fill="{c["blue_bg"]}" stroke="{c["blue"]}" stroke-width="1.15"/>')
    s.append(f'<text x="344" y="{y + 11}" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{c["blue"]}">DECODE</text>')
    s.append(f'<text x="344" y="{y + 22}" text-anchor="middle" class="mono" font-size="8.5" fill="{c["muted"]}">memory-bound</text>')
    # link + moving KV blocks
    ly = y + h / 2
    s.append(f'<line x1="132" y1="{ly}" x2="292" y2="{ly}" stroke="{c["line"]}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    s.append(f'<polygon points="287,{ly - 3.5} 293,{ly} 287,{ly + 3.5}" fill="{c["muted"]}"/>')
    for i in range(3):
        cls = "kv" + ("" if i == 0 else f" kv{i}")
        s.append(f'<g class="{cls}"><rect x="134" y="{ly - 6}" width="14" height="12" rx="2.5" fill="{c["green_bg"]}" stroke="{c["green"]}" stroke-width="1"/>'
                 f'<line x1="137" y1="{ly - 2}" x2="145" y2="{ly - 2}" stroke="{c["green"]}" stroke-width="0.9"/>'
                 f'<line x1="137" y1="{ly + 2}" x2="145" y2="{ly + 2}" stroke="{c["green"]}" stroke-width="0.9"/></g>')
    return s


def track_infra(c):
    W, H = 424, 204
    s = card_frame(c, W, H, "01 / LLM INFERENCE", c["blue"],
                   f'<text x="400" y="29" text-anchor="end" class="mono lbl">CORE WORK</text>', "01: LLM inference")
    rows = [("focus", "Make large models serve faster"),
            ("spec", f'adaptive spec decoding{dot(c)}EAGLE'),
            ("serving", f'PD disagg{dot(c)}KV cache{dot(c)}Torch TPU')]
    for i, (k, v) in enumerate(rows):
        y = 66 + 22 * i
        s.append(f'<text x="22" y="{y}" class="mono k" font-size="11.5">{k}</text><text x="94" y="{y}" class="mono v" font-size="11.5">{v}</text>')
    s.append(f'<rect x="20" y="126" width="384" height="62" rx="7" fill="{c["panel"]}" stroke="{c["line"]}"/>')
    s.extend(pd_panel(c))
    s.append('</svg>')
    return "\n".join(s)


def track_agent(c):
    W, H = 424, 204
    s = card_frame(c, W, H, "02 / KERNEL AGENT", c["green"],
                   f'<text x="400" y="29" text-anchor="end" class="mono lbl">EVAL ON H200</text>', "02: Kernel agent")
    rows = [("focus", "Agent that writes CUDA kernels", c["text"], ""),
            ("public", "kernel-agent-eval-public ↗", c["green"], ' font-weight="600"'),
            ("vs", "same LLM, single-turn best of 5", c["muted"], "")]
    for i, (k, v, col, extra) in enumerate(rows):
        y = 66 + 22 * i
        s.append(f'<text x="22" y="{y}" class="mono k" font-size="11.5">{k}</text><text x="94" y="{y}" class="mono" font-size="11.5" fill="{col}"{extra}>{v}</text>')
    s.append(f'<rect x="20" y="126" width="384" height="62" rx="7" fill="{c["panel"]}" stroke="{c["line"]}"/>')
    s.append(f'<text x="32" y="141" class="mono lbl">GEOMEAN SPEEDUP</text>')
    s.append(f'<text x="392" y="141" text-anchor="end" class="mono lbl"><tspan fill="{c["green"]}">■ agent</tspan>  <tspan fill="{c["dim"]}">■ one-shot</tspan></text>')
    scale = 3.0
    for i, (name, a, b) in enumerate([("KernelBench-V", 2.82, 1.35), ("FlashInfer", 1.83, 1.55)]):
        y = 152 + 18 * i
        s.append(f'<text x="32" y="{y+7}" class="mono lbl" fill="{c["sub"]}">{name}</text>')
        s.append(f'<rect x="128" y="{y}" width="{180*a/scale:.1f}" height="5" rx="2.5" fill="{c["green"]}"/>')
        s.append(f'<rect x="128" y="{y+6}" width="{180*b/scale:.1f}" height="4" rx="2" fill="{c["dim"]}"/>')
        s.append(f'<text x="392" y="{y+7}" text-anchor="end" class="mono lbl"><tspan fill="{c["green"]}">{a:.2f}×</tspan> / {b:.2f}×</text>')
    s.append('</svg>')
    return "\n".join(s)



BADGE = {"MERGED": ("purple", "purple_bg"), "APPROVED": ("green", "green_bg"), "WORKING": ("orange", "orange_bg")}


def upstream(c, rows, counts, author, hidden=0):
    """rows: list of (state, label, desc, metric); counts: dict state -> number of PRs."""
    W = 860
    n = max(len(rows), 1)
    H = 44 + 16 + 26 * n + 50
    parts = [f"{counts[k]} {k.lower()}" for k in ("MERGED", "APPROVED", "WORKING") if counts.get(k)]
    pill_txt = " · ".join(parts) or "none yet"
    pw = 16 + 6.3 * len(pill_txt)
    pill = (f'<rect x="{838-pw:.1f}" y="14" width="{pw:.1f}" height="19" rx="9.5" fill="{c["purple_bg"]}" stroke="{c["purple"]}"/>'
            f'<text x="{838-pw/2:.1f}" y="27" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{c["purple"]}">{pill_txt}</text>')
    s = card_frame(c, W, H, "03 / UPSTREAM CONTRIBUTIONS", c["purple"], pill, "03: Upstream contributions")
    for i, (st, label, desc, metric) in enumerate(rows):
        y = 64 + 26 * i
        col, bg = (c[k] for k in BADGE[st])
        s.append(f'<rect x="22" y="{y}" width="66" height="17" rx="8.5" fill="{bg}" stroke="{col}"/>')
        s.append(f'<text x="55" y="{y+12}" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" fill="{col}">{esc(st)}</text>')
        s.append(f'<text x="100" y="{y+12.5}" class="mono" font-size="11.5" font-weight="600" fill="{c["text"]}">{esc(label)}</text>')
        s.append(f'<text x="322" y="{y+12.5}" class="sans" font-size="12" fill="{c["sub"]}">{esc(desc)}</text>')
        s.append(f'<text x="838" y="{y+12.5}" text-anchor="end" class="mono" font-size="11" fill="{c["muted"]}">{esc(metric)}</text>')
    fy = 64 + 26 * n + 6
    s.append(f'<line x1="20" y1="{fy}" x2="840" y2="{fy}" stroke="{c["line"]}"/>')
    s.append(f'<text x="22" y="{fy+22}" class="mono" font-size="10" fill="{c["muted"]}"><tspan fill="{c["green"]}">$</tspan> gh search prs --author {esc(author)}</text>')
    s.append(f'<text x="838" y="{fy+22}" text-anchor="end" class="mono" font-size="10" fill="{c["muted"]}">{f"+{hidden} more in review · " if hidden else ""}auto-updated every 3h · click to view all</text>')
    s.append('</svg>')
    return "\n".join(s)


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(name, fn):
    os.makedirs(OUT, exist_ok=True)
    for t, c in THEMES.items():
        with open(os.path.join(OUT, f"{name}-{t}.svg"), "w") as f:
            f.write(fn(c))


if __name__ == "__main__":
    for name, fn in [("header", hero), ("track-infra", track_infra), ("track-agent", track_agent)]:
        write(name, fn)
    print("static cards written")
