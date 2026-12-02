"""Draws the figures in the Seagate write-up as SVG files in src/charts.

Numbers come from the STX model (Dashboard, DCF and Comps tabs, Nov 18, 2026) and the
figures in the report. Run:  python3 scripts/stx_charts.py
"""
from aar_charts import OUT, BLUE, OCHRE, TEAL, RUST, GRAY, W, svg, text, bar, grid, legend


def m(v):
    return ('−' if v < 0 else '+') + f'${abs(v):,.0f}M'


# Figure 1: gross profit bridge FY26 to FY27E --------------------------------
def gp_bridge():
    steps = [('FY2026', 5559, True), ('Volume', 1148.1, False), ('Price per EB', 4274.8, False),
             ('Cost per EB', 323.7, False), ('Edge IoT', 291.0, False), ('Other', 3.4, False), ('FY2027E', 11599.9, True)]
    H, x0, x1, top, bot = 330, 64, W - 16, 56, 284
    lo, hi = 0, 12000
    sc = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    b = [text(0, 18, 'About 70% of this year’s gross profit growth is price', 't'),
         text(0, 38, 'Gross profit, $ millions, FY2026 to FY2027E (my base case)'),
         grid([0, 3000, 6000, 9000, 12000], sc, x0, x1, lambda t: f'${t:,.0f}', zero=0)]
    gw = (x1 - x0) / len(steps)
    bw = 64
    running = 0.0
    for i, (name, v, total) in enumerate(steps):
        x = x0 + gw * i + (gw - bw) / 2
        if total:
            running = v
            b.append(bar(x, sc(0), sc(v), bw, BLUE, f'{name}: ${v:,.0f}M'))
            b.append(text(x + bw / 2, sc(v) - 8, f'${v:,.0f}M', 'v', 'middle'))
        else:
            color = OCHRE if name == 'Price per EB' else TEAL
            b.append(bar(x, sc(running), sc(running + v), bw, color, f'{name}: {m(v)}', r=2))
            b.append(text(x + bw / 2, sc(running + v) - 8, m(v), 'v', 'middle'))
            running += v
        if i < len(steps) - 1:
            nx = x0 + gw * (i + 1) + (gw - bw) / 2
            b.append(f'<line class="axis" x1="{x + bw:.1f}" y1="{sc(running):.1f}" x2="{nx:.1f}" y2="{sc(running):.1f}"/>')
        b.append(text(x0 + gw * i + gw / 2, bot + 24, name, 'cat', 'middle'))
    return svg(H, 'Gross profit bridge from 5.6 billion dollars in FY2026 to 11.6 billion in FY2027, with 4.3 billion from price per exabyte', '\n'.join(b))


# Figure 2: gross margin history and cases -----------------------------------
def margins():
    years = ['FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'FY27', 'FY28', 'FY29', 'FY30', 'FY31']
    actual = [.2731, .2975, .1830, .2345, .3518, .4558]
    cases = [('Bull', TEAL, '0', [.4558, .5913, .6488, .6872, .7085, .7281]),
             ('Base', BLUE, '0', [.4558, .5906, .6426, .6258, .6267, .6276]),
             ('Bear', OCHRE, '0', [.4558, .5906, .6277, .4941, .5137, .5766]),
             ('AI bust', RUST, '0', [.4558, .5906, .6272, .5647, .4157, .3723])]
    H, x0, x1, top, bot = 360, 48, W - 90, 72, 318
    lo, hi = 0.1, 0.8
    sc = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    xs = [x0 + 14 + i * (x1 - x0 - 28) / (len(years) - 1) for i in range(len(years))]
    b = [text(0, 18, 'Today’s margin is far above Seagate’s old ceiling', 't'),
         legend([('Actual', '#15191E', '0')] + [(n, c, d) for n, c, d, _ in cases], 0, 46),
         grid([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8], sc, x0, x1, lambda t: f'{t * 100:.0f}%')]
    b.append(f'<rect x="{x0}" y="{sc(.33):.1f}" width="{x1 - x0}" height="{sc(.30) - sc(.33):.1f}" fill="{GRAY}" opacity="0.18"/>')
    b.append(text(x0 + 8, sc(.33) - 6, 'Management’s 2021 target, 30% to 33%'))
    b.append(f'<line class="axis" x1="{xs[5]:.1f}" y1="{top}" x2="{xs[5]:.1f}" y2="{bot}" stroke-dasharray="3 4"/>')
    b.append(text(xs[5] + 6, top + 12, 'My model →'))
    for name, color, _, vals in cases:
        pts = ' '.join(f'{xs[5 + i]:.1f},{sc(v):.1f}' for i, v in enumerate(vals))
        b.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
        b.append(f'<circle cx="{xs[-1]:.1f}" cy="{sc(vals[-1]):.1f}" r="4" fill="{color}" stroke="#fff" stroke-width="2"><title>{name}, FY31: {vals[-1] * 100:.1f}%</title></circle>')
        b.append(text(xs[-1] + 10, sc(vals[-1]) + 4, f'{name} {vals[-1] * 100:.0f}%', 'v halo'))
    pts = ' '.join(f'{xs[i]:.1f},{sc(v):.1f}' for i, v in enumerate(actual))
    b.append(f'<polyline points="{pts}" fill="none" stroke="#15191E" stroke-width="2" stroke-linejoin="round"/>')
    for i, v in enumerate(actual):
        b.append(f'<circle cx="{xs[i]:.1f}" cy="{sc(v):.1f}" r="4" fill="#15191E" stroke="#fff" stroke-width="2"><title>{years[i]}: {v * 100:.1f}%</title></circle>')
    b.append(text(xs[5] - 8, sc(actual[5]) + 18, '45.6%', 'v halo', 'end'))
    b.append(text(xs[2], sc(actual[2]) + 18, '18.3%', 'v halo', 'middle'))
    for x, y in zip(xs, years):
        b.append(text(x, bot + 22, y, 'cat', 'middle'))
    return svg(H, 'GAAP gross margin from FY2021 to FY2026 and my four cases to FY2031, against the 30 to 33 percent 2021 target', '\n'.join(b))


# Figure 4: revenue mix ---------------------------------------------------------
def mix():
    rows = [('FY2025', .75), ('FY2026', .80), ('Q1 FY2027', .81)]
    H, x0, x1, top = 220, 96, W - 16, 64
    sx = lambda v: x0 + v * (x1 - x0)
    b = [text(0, 18, 'Data centers are now 81% of revenue', 't'),
         legend([('Data center', BLUE, None), ('Edge IoT', OCHRE, None)], 0, 46)]
    for i, (name, dc) in enumerate(rows):
        y = top + i * 44
        b.append(text(x0 - 10, y + 20, name, 'cat', 'end'))
        b.append(f'<rect x="{x0}" y="{y}" width="{sx(dc) - x0 - 1:.1f}" height="28" rx="3" fill="{BLUE}"><title>{name}: data center {dc * 100:.0f}%</title></rect>')
        b.append(f'<rect x="{sx(dc) + 1:.1f}" y="{y}" width="{x1 - sx(dc) - 1:.1f}" height="28" rx="3" fill="{OCHRE}"><title>{name}: Edge IoT {(1 - dc) * 100:.0f}%</title></rect>')
        b.append(f'<text x="{x0 + 10}" y="{y + 19}" style="fill: #fff; font-weight: 600">{dc * 100:.0f}%</text>')
        b.append(f'<text x="{x1 - 10}" y="{y + 19}" text-anchor="end" style="fill: #fff; font-weight: 600">{(1 - dc) * 100:.0f}%</text>')
    return svg(H, 'Data center share of revenue: 75% in FY2025, 80% in FY2026, 81% in Q1 FY2027', '\n'.join(b))


# Figure 6: finished-goods days ----------------------------------------------
def fg_days():
    data = [('FY21', 18.1, False), ('FY22', 25.2, False), ('FY23', 13.1, False), ('FY24', 10.0, False),
            ('FY25', 14.1, False), ('FY26', 9.7, False), ('Q1 FY27', 11.4, True)]
    H, x0, x1, top, bot = 320, 48, W - 16, 56, 270
    lo, hi = 0, 30
    sc = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    b = ['<defs><pattern id="hatch-stx" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<rect width="6" height="6" fill="{BLUE}" opacity="0.35"/><line x1="0" y1="0" x2="0" y2="6" stroke="{BLUE}" stroke-width="3"/></pattern></defs>',
         text(0, 18, 'Last cycle, finished drives piled up before the crash', 't'),
         text(0, 38, 'Finished-goods inventory in days of cost of revenue'),
         grid([0, 10, 20, 30], sc, x0, x1, lambda t: f'{t:.0f}', zero=0)]
    gw = (x1 - x0) / len(data)
    bw = 64
    for i, (yr, d, est) in enumerate(data):
        x = x0 + gw * i + (gw - bw) / 2
        color = 'url(#hatch-stx)' if est else (RUST if yr == 'FY22' else BLUE)
        b.append(bar(x, sc(0), sc(d), bw, color, f'{yr}: {d:.1f} days'))
        b.append(text(x + bw / 2, sc(d) - 8, f'{d:.0f} days', 'v', 'middle'))
        b.append(text(x + bw / 2, bot + 22, yr, 'cat', 'middle'))
    b.append(text(x0 + gw * 1.5 + 4, sc(25.2) - 24, 'Before the FY23 downturn'))
    return svg(H, 'Finished-goods days: 25 in FY2022 before the downturn, about 11 in Q1 FY2027', '\n'.join(b))


# Figure 8: DCF bridge to value, then the premium to price ---------------------
def dcf_bridge():
    steps = [('Cash flows', 156.96, False), ('Terminal value', 221.11, False), ('Cash', 7.34, False),
             ('Debt', -15.37, False), ('Leases', -1.26, False), ('My value', 368.78, True),
             ('Premium', 208.60, False), ('Dec 2 price', 577.38, True)]
    H, x0, x1, top, bot = 340, 48, W - 16, 56, 284
    lo, hi = 0, 600
    sc = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    b = [text(0, 18, 'The market pays $209 a share above my value', 't'),
         text(0, 38, '$ per share. Present values from an exit-multiple DCF, 10x normalized EBITDA, 12.3% WACC.'),
         grid([0, 150, 300, 450, 600], sc, x0, x1, lambda t: f'${t:.0f}', zero=0)]
    gw = (x1 - x0) / len(steps)
    bw = 58
    running = 0.0
    for i, (name, v, total) in enumerate(steps):
        x = x0 + gw * i + (gw - bw) / 2
        if total:
            running = v
            b.append(bar(x, sc(0), sc(v), bw, BLUE if name == 'My value' else '#15191E', f'{name}: ${v:.2f}'))
            b.append(text(x + bw / 2, sc(v) - 8, f'${v:.0f}', 'v', 'middle'))
        else:
            color = RUST if name == 'Premium' else (TEAL if v >= 0 else OCHRE)
            end = running + v
            b.append(bar(x, sc(running), sc(end), bw, color, f'{name}: {v:+.2f}', r=2))
            lbl = (f'+${v:.0f}' if v >= 0 else f'−${-v:.0f}')
            b.append(text(x + bw / 2, (sc(end) - 8) if v >= 0 else (sc(end) + 16), lbl, 'v', 'middle'))
            running = end
        if i < len(steps) - 1:
            nx = x0 + gw * (i + 1) + (gw - bw) / 2
            b.append(f'<line class="axis" x1="{x + bw:.1f}" y1="{sc(running):.1f}" x2="{nx:.1f}" y2="{sc(running):.1f}"/>')
        b.append(text(x0 + gw * i + gw / 2, bot + 22, name, 'cat', 'middle'))
    return svg(H, 'From discounted cash flows to a value of 368.78 dollars a share, and a 208.60 dollar premium to the 577.38 dollar price', '\n'.join(b))


# Figure 9: value ranges by method -----------------------------------------------
def valuation():
    rows = [('DCF, AI bust', 127.57, 143.84, RUST), ('DCF, Gordon check', 162.50, 534.55, BLUE),
            ('DCF, 10x exit', 195.84, 646.61, BLUE), ('Peer multiples', 132.38, 461.98, TEAL),
            ('Street targets', 700.0, 1588.0, GRAY), ('52-week range', 250.53, 1145.0, GRAY)]
    H, x0, x1, top = 360, 150, W - 16, 56
    lo, hi = 0, 1600
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    rh = 40
    bot = top + rh * len(rows)
    b = [text(0, 18, 'Only the exit Bull case and the Street clear today’s price', 't'),
         text(0, 38, '$ per share, low to high by method. Line: $577.38, the Dec 2 close.')]
    for t in range(0, 1601, 400):
        b.append(f'<line class="grid" x1="{sx(t):.1f}" y1="{top}" x2="{sx(t):.1f}" y2="{bot}"/>')
        b.append(text(sx(t), bot + 18, f'${t:,}', anchor='middle'))
    b.append(f'<line x1="{sx(577.38):.1f}" y1="{top - 6}" x2="{sx(577.38):.1f}" y2="{bot}" stroke="{RUST}" stroke-width="2"/>')
    for i, (name, a, z, color) in enumerate(rows):
        y = top + rh * i + 10
        b.append(text(x0 - 10, y + 15, name, 'cat', 'end'))
        b.append(f'<rect x="{sx(a):.1f}" y="{y}" width="{max(sx(z) - sx(a), 3):.1f}" height="20" rx="3" fill="{color}"><title>{name}: ${a:,.0f} to ${z:,.0f}</title></rect>')
        lbl = f'${a:,.0f} to ${z:,.0f}'
        if z > 1300:
            b.append(text(sx(a) - 8, y + 15, lbl, 'v halo', 'end'))
        else:
            b.append(text(sx(z) + 8, y + 15, lbl, 'v halo'))
    return svg(H, 'Value ranges by method against the 577.38 dollar Dec 2 close', '\n'.join(b))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [('stx-gp-bridge', gp_bridge), ('stx-margins', margins), ('stx-mix', mix),
                     ('stx-fg-days', fg_days), ('stx-dcf-bridge', dcf_bridge), ('stx-valuation', valuation)]:
        (OUT / f'{name}.svg').write_text(fn(), encoding='utf-8')
        print('wrote', name)
