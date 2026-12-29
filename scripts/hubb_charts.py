"""Draws the ten figures in the Hubbell (HUBB) report as SVG files in src/charts.

The numbers are the ones behind the charts in the report (the Word charts, which come
from the model's Chart Data tab). Run:  python3 scripts/hubb_charts.py
"""
from aar_charts import OUT, BLUE, OCHRE, TEAL, RUST, GRAY, W, svg, text, bar, legend, grid

PRICE = 435.02          # share price used in the report (November 2026)
LIGHT_BLUES = ['#B9CCE6', '#86A6D3', BLUE, '#1F4A82', '#14335C']   # 11.5x to 17.5x exit, light to dark


def path(points):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in points)


def line(points, color, width=2, dash=None, tip=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    t = f'<title>{tip}</title>' if tip else ''
    return f'<path d="{path(points)}" fill="none" stroke="{color}" stroke-width="{width}"{d} stroke-linejoin="round">{t}</path>'


def dot(x, y, color, tip, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="#fff" stroke-width="2"><title>{tip}</title></circle>'


def price_line(x0, x1, y, label=f'Price used in the report, ${PRICE:,.2f}', anchor_x=None, above=True):
    out = [f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{RUST}" stroke-width="2" stroke-dasharray="6 4"/>']
    out.append(text(anchor_x if anchor_x is not None else x1, y - 7 if above else y + 16, label, 'halo', 'end' if anchor_x is None else 'start'))
    return '\n'.join(out)


def usd(v, d=0):
    return f'${v:,.{d}f}'


# 1. Football field -------------------------------------------------------
def football():
    rows = [('52-week trading range', 403.82, 565.50, GRAY),
            ('Comps: EV / EBITDA', 312.87, 613.23, TEAL),
            ('Comps: NTM P/E', 376.98, 494.52, TEAL),
            ('DCF: perpetuity growth', 343.90, 495.53, BLUE),
            ('DCF: exit multiple', 404.40, 518.44, BLUE),
            ('Scenarios: bear to bull', 296.96, 521.02, OCHRE)]
    H, x0, x1, top, rh = 330, 190, W - 20, 52, 38
    lo, hi = 250, 650
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    bot = top + rh * len(rows)
    b = [text(0, 18, 'Figure 1: Valuation football field', 't'),
         text(0, 38, 'Value per share by method, low to high.')]
    for t in range(250, 651, 50):
        b.append(f'<line class="grid" x1="{sx(t):.1f}" y1="{top}" x2="{sx(t):.1f}" y2="{bot}"/>')
        b.append(text(sx(t), bot + 18, f'${t}', anchor='middle'))
    for i, (name, a, z, color) in enumerate(rows):
        y = top + rh * i + 9
        b.append(text(x0 - 10, y + 15, name, 'cat', 'end'))
        b.append(f'<rect x="{sx(a):.1f}" y="{y}" width="{sx(z) - sx(a):.1f}" height="20" rx="4" fill="{color}"><title>{name}: ${a:,.0f} to ${z:,.0f}</title></rect>')
        b.append(text(sx(a) - 6, y + 15, usd(a), 'v halo', 'end'))
        b.append(text(sx(z) + 6, y + 15, usd(z), 'v halo'))
    px = sx(PRICE)
    b.append(f'<line x1="{px:.1f}" y1="{top - 6}" x2="{px:.1f}" y2="{bot}" stroke="{RUST}" stroke-width="2"/>')
    b.append(text(px + 6, bot + 36, f'Price used in the report: ${PRICE:,.2f}', 'halo'))
    return svg(H + 10, 'Valuation football field: ranges by method against the 435 dollar share price', '\n'.join(b))


# 2. Revenue by segment ----------------------------------------------------
YEARS_25_32 = ['FY2025A', 'FY2026E', 'FY2027E', 'FY2028E', 'FY2029E', 'FY2030E', 'FY2031E', 'FY2032E']


def segments():
    series = [('Utility Solutions', BLUE, [3672.3, 4025.9995, 4307.8195, 4609.3668, 4908.9757, 5178.9693, 5437.9178, 5709.8137]),
              ('Electrical, excluding data centers', TEAL, [1955.07, 2559.8845, 2998.4776, 3178.3862, 3337.3055, 3470.7978, 3609.6297, 3754.0149]),
              ('Data centers', OCHRE, [217.23, 347.568, 451.8384, 533.1693, 597.1496, 644.9216, 683.6169, 724.6339])]
    H, x0, x1, top, bot = 360, 60, W - 10, 74, 318
    hi = 11000
    sc = lambda v: top + (hi - v) / hi * (bot - top)
    b = [text(0, 18, 'Figure 2: Revenue by segment', 't'),
         legend([(n, c, None) for n, c, _ in series], 0, 46),
         grid(range(0, 11001, 2000), sc, x0, x1, lambda t: f'{t:,.0f}', zero=0),
         text(x0 - 8, top - 12, '$M', anchor='end')]
    gw = (x1 - x0) / len(YEARS_25_32)
    bw = 50
    for i, yr in enumerate(YEARS_25_32):
        x = x0 + gw * i + (gw - bw) / 2
        base = 0
        for j, (name, color, vals) in enumerate(series):
            v = vals[i]
            y_lo, y_hi = sc(base), sc(base + v)
            gap = 1 if j > 0 else 0       # 2px surface gap between stacked segments
            top_seg = j == len(series) - 1
            if top_seg:
                b.append(bar(x, y_lo - gap, y_hi, bw, color, f'{yr} {name}: ${v:,.0f}M'))
            else:
                b.append(f'<rect x="{x:.1f}" y="{y_hi + 1:.1f}" width="{bw}" height="{max(y_lo - y_hi - 1 - gap, 0):.1f}" fill="{color}"><title>{yr} {name}: ${v:,.0f}M</title></rect>')
            base += v
        b.append(text(x + bw / 2, sc(base) - 7, f'{base:,.0f}', 'v', 'middle'))
        b.append(text(x + bw / 2, bot + 20, yr, 'cat', 'middle'))
    return svg(H, 'Revenue by segment, FY2025 to FY2032: Utility, Electrical excluding data centers, and data centers, stacked', '\n'.join(b))


# 3. DCF sensitivity: WACC x exit multiple --------------------------------
def sensitivity():
    waccs = [7.8, 8.3, 8.8, 9.3, 9.8]
    lines = [('11.5x', [395.2, 383.7, 372.7, 361.9, 351.5]), ('13.0x', [441.3, 428.6, 416.3, 404.4, 392.8]),
             ('14.5x (base)', [487.5, 473.5, 460.0, 446.9, 434.2]), ('16.0x', [533.7, 518.4, 503.7, 489.4, 475.5]),
             ('17.5x', [579.8, 563.3, 547.4, 531.9, 516.9])]
    H, x0, x1, top, bot = 360, 60, W - 110, 56, 312
    lo, hi = 300, 600
    sy = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    sx = lambda w: x0 + (w - 7.8) / 2.0 * (x1 - x0)
    b = [text(0, 18, 'Figure 3: DCF sensitivity to WACC and exit multiple', 't'),
         text(0, 38, 'Exit-multiple DCF value per share. Each line is one exit EV/EBITDA multiple.'),
         grid(range(300, 601, 50), sy, x0, x1, lambda t: f'${t}')]
    for w in waccs:
        b.append(text(sx(w), bot + 20, f'{w:.1f}%', 'cat', 'middle'))
    b.append(text((x0 + x1) / 2, bot + 40, 'WACC', anchor='middle'))
    for (name, vals), color in zip(lines, LIGHT_BLUES):
        pts = [(sx(w), sy(v)) for w, v in zip(waccs, vals)]
        b.append(line(pts, color, 2.5 if 'base' in name else 2, tip=f'{name} exit'))
        b.append(text(x1 + 8, sy(vals[-1]) + 4, f'{name} exit' if 'base' not in name else '14.5x exit (base)', 'v' if 'base' in name else ''))
    b.append(dot(sx(8.8), sy(460.0), BLUE, 'Base: 8.8% WACC, 14.5x exit, $460'))
    b.append(text(sx(8.8) + 8, sy(460.0) - 10, '$460 base', 'v halo'))
    b.append(price_line(x0, x1, sy(PRICE), label=f'${PRICE:,.2f}', anchor_x=x0 + 6, above=False))
    return svg(H + 10, 'Exit-multiple DCF value per share by WACC from 7.8 to 9.8 percent, for exit multiples from 11.5x to 17.5x; base 460 dollars', '\n'.join(b))


# 4. Reverse DCF: growth the price implies --------------------------------
def reverse_dcf():
    # DCF value at each FY2026-32 revenue CAGR, -2% to 16% in 0.25% steps (model, Reverse DCF tab)
    ys = [236.85, 240.72, 244.65, 248.62, 252.63, 256.70, 260.81, 264.97, 269.18, 273.44, 277.75, 282.11, 286.52, 290.99, 295.50,
          300.07, 304.68, 309.36, 314.08, 318.86, 323.70, 328.59, 333.54, 338.54, 343.60, 348.72, 353.90, 359.13, 364.43, 369.78,
          375.19, 380.67, 386.21, 391.80, 397.46, 403.19, 408.98, 414.83, 420.74, 426.73, 432.78, 438.89, 445.07, 451.32, 457.64,
          464.03, 470.48, 477.01, 483.61, 490.28, 497.02, 503.84, 510.72, 517.69, 524.72, 531.84, 539.03, 546.29, 553.63, 561.05,
          568.55, 576.13, 583.79, 591.53, 599.35, 607.26, 615.25, 623.32, 631.47, 639.71, 648.04, 656.45, 664.95]
    xs = [-0.02 + 0.0025 * i for i in range(len(ys))]
    H, x0, x1, top, bot = 340, 60, W - 16, 56, 296
    lo, hi = 200, 700
    sy = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    sx = lambda g: x0 + (g + 0.02) / 0.18 * (x1 - x0)
    b = [text(0, 18, 'Figure 4: Growth the share price implies', 't'),
         text(0, 38, 'DCF value per share at each FY2026-32 revenue growth rate, other drivers at my base case.'),
         grid(range(200, 701, 100), sy, x0, x1, lambda t: f'${t}')]
    for g in [-0.02, 0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.16]:
        b.append(text(sx(g), bot + 20, f'{g * 100:.0f}%'.replace('-', '\u2212'), 'cat', 'middle'))
    b.append(text((x0 + x1) / 2, bot + 40, 'Revenue growth per year, FY2026-32', anchor='middle'))
    b.append(line([(sx(x), sy(y)) for x, y in zip(xs, ys)], BLUE, 2.5, tip='DCF value at each growth rate'))
    b.append(price_line(x0, x1, sy(PRICE), label=f'${PRICE:,.2f}', anchor_x=x0 + 6))
    mx, bx = 0.0809, 0.0663
    b.append(dot(sx(mx), sy(PRICE), RUST, 'Market-implied growth: 8.1%'))
    b.append(text(sx(mx) + 10, sy(PRICE) + 20, 'Price implies 8.1%', 'v halo'))
    b.append(dot(sx(bx), sy(400.33), BLUE, 'My base case: 6.6%'))
    b.append(text(sx(bx) + 10, sy(400.33) + 18, 'My base case, 6.6%', 'v halo'))
    return svg(H + 10, 'Reverse DCF: the 435 dollar price implies 8.1 percent annual revenue growth, against 6.6 percent in my base case', '\n'.join(b))


# 5. DCF value by scenario vs price ----------------------------------------
def scenario_values():
    cases = [('Bear', 297, RUST), ('Street', 433, GRAY), ('Base', 433, BLUE), ('Bull', 521, TEAL)]
    H, x0, x1, top, bot = 320, 60, W - 16, 56, 280
    hi = 600
    sy = lambda v: top + (hi - v) / hi * (bot - top)
    b = [text(0, 18, 'Figure 5: DCF value by scenario vs current price', 't'),
         text(0, 38, 'Blended DCF value per share (50% exit multiple, 50% perpetuity growth).'),
         grid(range(0, 601, 100), sy, x0, x1, lambda t: f'${t}', zero=0)]
    gw = (x1 - x0) / len(cases)
    bw = 90
    for i, (name, v, color) in enumerate(cases):
        x = x0 + gw * i + (gw - bw) / 2
        b.append(bar(x, sy(0), sy(v), bw, color, f'{name}: ${v}'))
        b.append(text(x + bw / 2, sy(v) - 8, f'${v}', 'v halo', 'middle'))
        b.append(text(x + bw / 2, bot + 20, name, 'cat', 'middle'))
    b.append(price_line(x0, x1, sy(PRICE), label=f'${PRICE:,.2f}', anchor_x=x0 + 6))
    return svg(H, 'Blended DCF value by scenario: bear 297, street 433, base 433, bull 521 dollars, against the 435 dollar price', '\n'.join(b))


# 6. What moves the base value (tornado) ------------------------------------
def tornado():
    rows = [('WACC (\u00b10.5 pt)', -26.21, 30.12), ('Exit EV/EBITDA (\u00b11.5x)', -21.84, 21.84),
            ('Terminal growth (\u00b10.5 pt)', -14.24, 16.92), ('Utility organic growth (\u00b11 pt/yr)', -13.41, 14.02),
            ('Non-DC Electrical growth (\u00b11 pt/yr)', -8.30, 8.68), ('Data center growth (\u00b15 pt/yr)', -6.90, 8.51),
            ('Electrical margin (\u00b11 pt)', -6.43, 6.43), ('Terminal margin (\u00b10.5 pt)', -4.18, 4.18), ('Capex (\u00b110%)', -0.74, 0.74)]
    H, x0, x1, top, rh = 400, 290, W - 50, 74, 32
    lo, hi = -35, 35
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    bot = top + rh * len(rows)
    b = [text(0, 18, 'Figure 6: What moves the base value', 't'),
         text(0, 38, 'Change in value per share from the $433 base blended DCF value.'),
         legend([('Lower value', RUST, None), ('Higher value', TEAL, None)], 0, 60)]
    for t in range(-30, 31, 10):
        cls = 'axis' if t == 0 else 'grid'
        b.append(f'<line class="{cls}" x1="{sx(t):.1f}" y1="{top - 4}" x2="{sx(t):.1f}" y2="{bot}"/>')
        b.append(text(sx(t), bot + 18, (f'+${t}' if t > 0 else f'\u2212${-t}' if t < 0 else '$0'), anchor='middle'))
    for i, (name, dn, up) in enumerate(rows):
        y = top + rh * i + 6
        b.append(text(x0 - 12 - 0, y + 14, name, 'cat', 'end'))
        b.append(f'<rect x="{sx(dn):.1f}" y="{y}" width="{sx(0) - sx(dn) - 1:.1f}" height="20" rx="3" fill="{RUST}"><title>{name}: \u2212${-dn:.0f}</title></rect>')
        b.append(f'<rect x="{sx(0) + 1:.1f}" y="{y}" width="{sx(up) - sx(0) - 1:.1f}" height="20" rx="3" fill="{TEAL}"><title>{name}: +${up:.0f}</title></rect>')
        b.append(text(sx(dn) - 6, y + 14, f'\u2212${-dn:.0f}', 'v', 'end'))
        b.append(text(sx(up) + 6, y + 14, f'+${up:.0f}', 'v'))
    return svg(H, 'Tornado chart of base value sensitivity: WACC and exit multiple move value most, capex least', '\n'.join(b))


# 7. Base value vs Electrical margin --------------------------------------
def margin_value():
    cats = ['20%', '21%', '22% (base)', '23%', '24%', '25%']
    vals = [412, 423, 433, 444, 455, 465]
    H, x0, x1, top, bot = 320, 60, W - 30, 56, 270
    lo, hi = 400, 470
    sy = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    sx = lambda i: x0 + 30 + i / (len(cats) - 1) * (x1 - x0 - 60)
    b = [text(0, 18, 'Figure 7: Base value vs Electrical margin', 't'),
         text(0, 38, 'Base blended DCF value per share at each Electrical adjusted operating margin, FY2027-32.'),
         grid(range(400, 471, 10), sy, x0, x1, lambda t: f'${t}')]
    pts = [(sx(i), sy(v)) for i, v in enumerate(vals)]
    b.append(line(pts, BLUE, 2.5, tip='Base blended value'))
    for i, (c, v) in enumerate(zip(cats, vals)):
        b.append(dot(sx(i), sy(v), BLUE, f'{c}: ${v}', r=4))
        b.append(text(sx(i), sy(v) - 12, f'${v}', 'v halo', 'middle'))
        b.append(text(sx(i), bot + 20, c, 'cat', 'middle'))
    b.append(text((x0 + x1) / 2, bot + 40, 'Electrical adjusted operating margin, FY2027-32', anchor='middle'))
    b.append(price_line(x0, x1, sy(PRICE), label=f'${PRICE:,.2f}', anchor_x=x0 + 6, above=False))
    return svg(H + 10, 'Base value rises from 412 dollars at a 20 percent Electrical margin to 465 dollars at 25 percent; the price is 435 dollars', '\n'.join(b))


# 8. Adjusted operating margin: history and scenarios ----------------------
YEARS_19_32 = [f'FY{y}{"A" if y <= 2025 else "E"}' for y in range(2019, 2033)]


def margins():
    hist = [0.1509, 0.1540, 0.1454, 0.1592, 0.2080, 0.2193, 0.2268]
    scen = [('Bull', TEAL, None, [0.2268, 0.2311, 0.2428, 0.2455, 0.2455, 0.2455, 0.2455, 0.2455]),
            ('Street', GRAY, '5 4', [0.2268, 0.2311, 0.2315, 0.2314, 0.2314, 0.2315, 0.2316, 0.2316]),
            ('Base', BLUE, None, [0.2268, 0.2311, 0.2311, 0.2311, 0.2311, 0.2311, 0.2312, 0.2312]),
            ('Bear', RUST, None, [0.2268, 0.2311, 0.2167, 0.2067, 0.2048, 0.2104, 0.2129, 0.2130])]
    H, x0, x1, top, bot = 350, 56, W - 60, 74, 300
    lo, hi = 0.12, 0.26
    sy = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    sx = lambda i: x0 + 16 + i / 13 * (x1 - x0 - 32)
    b = [text(0, 18, 'Figure 8: Adjusted operating margin, history and scenarios', 't'),
         legend([('History', '#4D5560', '0')] + [(n, c, d or '0') for n, c, d, _ in scen], 0, 46),
         grid([0.12, 0.14, 0.16, 0.18, 0.20, 0.22, 0.24, 0.26], sy, x0, x1, lambda t: f'{t * 100:.0f}%')]
    for i, yr in enumerate(YEARS_19_32):
        if i % 2 == 0:
            b.append(text(sx(i), bot + 20, yr, 'cat', 'middle'))
    b.append(f'<line class="grid" x1="{(sx(6) + sx(7)) / 2:.1f}" y1="{top}" x2="{(sx(6) + sx(7)) / 2:.1f}" y2="{bot}" stroke-dasharray="3 3"/>')
    b.append(text((sx(6) + sx(7)) / 2 + 6, top + 12, 'Forecast'))
    b.append(line([(sx(i), sy(v)) for i, v in enumerate(hist)], '#4D5560', 2.5, tip='History'))
    for name, color, dash, vals in scen:
        b.append(line([(sx(6 + i), sy(v)) for i, v in enumerate(vals)], color, 2, dash, tip=name))
    ends = {'Bull': (0.2455, -2), 'Base': (0.2312, 2), 'Bear': (0.2130, 4)}
    for name, (v, off) in ends.items():
        b.append(text(sx(13) + 8, sy(v) + 4 + off, f'{name} {v * 100:.1f}%'))
    for i in (0, 4, 6):
        b.append(text(sx(i), sy(hist[i]) - 10, f'{hist[i] * 100:.1f}%', 'v halo', 'middle'))
    return svg(H, 'Adjusted operating margin rose from 15.1 percent in FY2019 to 22.7 percent in FY2025; forecasts range from 21.3 to 24.6 percent by FY2032', '\n'.join(b))


# 9. Adjusted EPS by scenario vs consensus --------------------------------
def eps():
    scen = [('Bull', TEAL, None, [18.24, 20.44, 25.19, 28.89, 31.97, 35.14, 38.36, 41.64]),
            ('Street', GRAY, '5 4', [18.24, 20.44, 23.05, 25.40, 27.73, 30.10, 32.78, 35.52]),
            ('Base', BLUE, None, [18.24, 20.44, 23.14, 25.65, 28.09, 30.41, 32.94, 35.50]),
            ('Bear', RUST, None, [18.24, 20.44, 20.37, 20.07, 21.17, 23.10, 24.98, 26.45])]
    cons = {1: 20.50, 2: 23.05}
    H, x0, x1, top, bot = 350, 56, W - 70, 74, 300
    lo, hi = 15, 45
    sy = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    sx = lambda i: x0 + 20 + i / 7 * (x1 - x0 - 40)
    b = [text(0, 18, 'Figure 9: Adjusted EPS by scenario vs consensus', 't'),
         legend([(n, c, d or '0') for n, c, d, _ in scen] + [('Consensus', OCHRE, None)], 0, 46),
         grid(range(15, 46, 5), sy, x0, x1, lambda t: f'${t}')]
    for i, yr in enumerate(YEARS_25_32):
        b.append(text(sx(i), bot + 20, yr, 'cat', 'middle'))
    for name, color, dash, vals in scen:
        b.append(line([(sx(i), sy(v)) for i, v in enumerate(vals)], color, 2, dash, tip=name))
    for name, v, off in [('Bull', 41.64, 0), ('Base', 35.50, -6), ('Street', 35.52, 8), ('Bear', 26.45, 0)]:
        b.append(text(sx(7) + 8, sy(v) + 4 + off, f'{name} ${v:.2f}'))
    for i, v in cons.items():
        b.append(f'<rect x="{sx(i) - 5:.1f}" y="{sy(v) - 5:.1f}" width="10" height="10" rx="2" fill="{OCHRE}" stroke="#fff" stroke-width="2"><title>Consensus {YEARS_25_32[i]}: ${v:.2f}</title></rect>')
    b.append(text(sx(2) - 4, sy(18.4), 'Consensus: $20.50 FY2026E, $23.05 FY2027E', 'v halo'))
    return svg(H, 'Adjusted EPS by scenario, FY2025 to FY2032, against consensus of 20.50 dollars for FY2026 and 23.05 dollars for FY2027', '\n'.join(b))


# 10. Free cash flow and leverage (two panels, not two axes) -----------------
def fcf_leverage():
    fcf = [504.9, 565.2, 453.6, 453.9, 715.1, 810.8, 874.7, None, 1084.7, 1132.4, 1278.2, 1403.7, 1511.9, 1605.5]
    lev = [2.06, 2.12, 1.75, 1.17, 1.56, 0.96, 1.33, 2.68, 2.31, 1.81, 1.33, 1.19, 0.87, 0.77]
    short = [y.replace('FY20', "'").replace('A', '').replace('E', '') for y in YEARS_19_32]
    H, top, bot = 370, 96, 316
    b = [text(0, 18, 'Figure 10: Free cash flow and leverage', 't'),
         text(0, 38, 'FY2019-25 actual, FY2026-32 my base case. FY2026E cash flow is not modeled.')]
    # left panel: free cash flow
    lx0, lx1 = 50, 372
    sy = lambda v: top + (1800 - v) / 1800 * (bot - top)
    b.append(text(lx0 - 40, top - 14, 'Free cash flow ($M)', 'cat'))
    b.append(grid(range(0, 1801, 600), sy, lx0, lx1, lambda t: f'{t:,.0f}', zero=0))
    gw = (lx1 - lx0) / len(fcf)
    bw = 15
    for i, v in enumerate(fcf):
        x = lx0 + gw * i + (gw - bw) / 2
        if v is None:
            b.append(text(x + bw / 2, sy(0) - 6, 'n/a', 'small', 'middle'))
        else:
            b.append(bar(x, sy(0), sy(v), bw, BLUE if i > 6 else GRAY, f'{YEARS_19_32[i]}: ${v:,.0f}M', r=3))
        if i % 2 == 0 or i == 13:
            b.append(text(x + bw / 2, bot + 18, short[i], 'cat', 'middle'))
    for i in (6, 13):
        x = lx0 + gw * i + (gw - bw) / 2
        b.append(text(x + bw / 2, sy(fcf[i]) - 6, f'{fcf[i]:,.0f}', 'v', 'middle'))
    # right panel: net debt / EBITDA
    rx0, rx1 = 436, W - 20
    sy2 = lambda v: top + (3.0 - v) / 3.0 * (bot - top)
    b.append(text(rx0 - 40, top - 14, 'Net debt / adj. EBITDA', 'cat'))
    b.append(grid([0, 1, 2, 3], sy2, rx0, rx1, lambda t: f'{t:.0f}x', zero=0))
    sx2 = lambda i: rx0 + 8 + i / 13 * (rx1 - rx0 - 16)
    b.append(line([(sx2(i), sy2(v)) for i, v in enumerate(lev[:7])], GRAY, 2.5, tip='Actual'))
    b.append(line([(sx2(i), sy2(v)) for i, v in enumerate(lev) if i >= 6], BLUE, 2.5, tip='Base case'))
    for i in range(14):
        if i % 2 == 0 or i == 13:
            b.append(text(sx2(i), bot + 18, short[i], 'cat', 'middle'))
    for i, dy in [(7, -10), (13, -10), (5, 18)]:
        b.append(dot(sx2(i), sy2(lev[i]), BLUE if i > 6 else GRAY, f'{YEARS_19_32[i]}: {lev[i]:.1f}x', r=4))
        b.append(text(sx2(i), sy2(lev[i]) + dy, f'{lev[i]:.1f}x', 'v halo', 'middle'))
    b.append(legend([('Actual', GRAY, None), ('My base case', BLUE, None)], 0, 58))
    return svg(H, 'Free cash flow rises from 875 million dollars in FY2025 to 1.6 billion in FY2032; net debt to EBITDA peaks at 2.7x after NSI and falls to 0.8x', '\n'.join(b))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [('football', football), ('segments', segments), ('sensitivity', sensitivity), ('reverse-dcf', reverse_dcf),
                     ('scenarios', scenario_values), ('tornado', tornado), ('margin-value', margin_value), ('margins', margins),
                     ('eps', eps), ('fcf', fcf_leverage)]:
        (OUT / f'hubb-{name}.svg').write_text(fn(), encoding='utf-8')
        print('wrote hubb-' + name)
