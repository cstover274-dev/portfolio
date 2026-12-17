"""Draws the figures used in trade notes as SVG files in src/charts.

Run:  python3 scripts/trade_charts.py
"""
from aar_charts import OUT, BLUE, TEAL, RUST, GRAY, W, svg, text


def gold_levels():
    """Gold short, Dec 15, 2026: zones, Fibonacci levels and the trade plan on one price scale."""
    H, top, bot = 470, 70, 440
    lo, hi = 3400, 4200
    y = lambda p: top + (hi - p) / (hi - lo) * (bot - top)
    cols = {'zones': (64, 214), 'fib': (234, 474), 'trade': (494, W - 4)}
    b = [text(0, 18, 'Short below old support, stop above the last lower high', 't'),
         text(0, 38, 'Micro gold futures (MGCG7), price levels on Dec 15, 2026')]
    for name, (x0, x1) in cols.items():
        label = {'zones': 'My ATR zones', 'fib': 'Fibonacci, 4,158.7 high to 3,453.6 low', 'trade': 'The trade'}[name]
        b.append(text(x0, top - 12, label, 'cat'))
    for p in range(3400, 4201, 100):
        b.append(f'<line class="grid" x1="56" y1="{y(p):.1f}" x2="{W - 4}" y2="{y(p):.1f}"/>')
        b.append(text(48, y(p) + 4, f'{p:,}', anchor='end'))

    # Zones
    x0, x1 = cols['zones']
    for name, a, z in [('R2', 3870, 3988), ('R1', 3720, 3836), ('Support', 3441, 3557)]:
        b.append(f'<rect x="{x0}" y="{y(z):.1f}" width="{x1 - x0}" height="{y(a) - y(z):.1f}" rx="3" fill="{GRAY}" opacity="0.28">'
                 f'<title>{name}: {a:,} to {z:,}</title></rect>')
        b.append(text(x0 + 8, y((a + z) / 2) + 4, f'{name} {a:,}\u2013{z:,}', 'v'))

    # Fibonacci
    x0, x1 = cols['fib']
    for label, p, dash in [('High 4,158.7', 4158.7, None), ('61.8%  3,889.4', 3889.4, '5 4'), ('50%  3,806.1', 3806.1, '5 4'),
                           ('38.2%  3,722.9', 3722.9, '5 4'), ('Low 3,453.6', 3453.6, None)]:
        d = f' stroke-dasharray="{dash}"' if dash else ''
        b.append(f'<line x1="{x0}" y1="{y(p):.1f}" x2="{x0 + 110}" y2="{y(p):.1f}" stroke="{BLUE}" stroke-width="2"{d}/>')
        b.append(text(x0 + 118, y(p) + 4, label, 'v'))

    # Trade plan
    x0, x1 = cols['trade']
    entry, stop, target = 3724.8, 3770.0, 3557.0
    bx = x0 + 4
    bw = 70
    b.append(f'<rect x="{bx}" y="{y(stop):.1f}" width="{bw}" height="{y(entry) - y(stop):.1f}" fill="{RUST}" opacity="0.85">'
             f'<title>Risk: 45.2 points, $452 per contract</title></rect>')
    b.append(f'<rect x="{bx}" y="{y(entry):.1f}" width="{bw}" height="{y(target) - y(entry):.1f}" fill="{TEAL}" opacity="0.85">'
             f'<title>Reward: 167.8 points, $1,678 per contract</title></rect>')
    lx = bx + bw + 10
    b.append(text(lx, y(stop) - 4, 'Stop 3,770', 'v halo'))
    b.append(text(lx, y(entry) + 14, 'Entry 3,725', 'v halo'))
    b.append(text(lx, y(target) + 4, 'Target 3,557', 'v halo'))
    b.append(text(lx, y(target) + 20, '$1,678 reward', 'halo'))
    b.append(text(lx, y(stop) - 20, '$452 risk', 'halo'))
    b.append(text(lx, y(3640) + 4, '3.7 to 1', 'v halo'))
    b.append(text(bx, bot + 22, 'Per contract, $10 a point', anchor='start'))
    return svg(H, 'Gold short plan: entry 3,725 just above the 38.2% retracement at 3,722.9, stop 3,770, target 3,557 at the top of support; '
                  'resistance zones R1 3,720 to 3,836 and R2 3,870 to 3,988', '\n'.join(b))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'gold-levels.svg').write_text(gold_levels(), encoding='utf-8')
    print('wrote gold-levels')
