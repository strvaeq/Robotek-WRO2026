#!/usr/bin/env python3
"""Draws the charts of the documentation (SVG files in other/media/) from the numbers of our tests.

    python3 tools/make_charts.py
"""
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / 'other/media'
FONT = 'font-family="Segoe UI, Helvetica, Arial, sans-serif"'
INK, MUTED, GRID = '#1f2328', '#59636e', '#d8dee4'
PURPLE, LILAC, GREEN, ORANGE, GREY = '#6f42c1', '#b9a2e8', '#2da44e', '#d97706', '#8c959f'


def text(x, y, value, size=14, color=INK, anchor='start', bold=False):
    weight = ' font-weight="600"' if bold else ''
    value = str(value).replace('&', '&amp;').replace('<', '&lt;')
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" fill="{color}" text-anchor="{anchor}"{weight}>{value}</text>'


def rect(x, y, w, h, color, radius=4):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{radius}" fill="{color}"/>'


def save(name, width, height, title, subtitle, parts):
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
           rect(0, 0, width, height, '#ffffff', 10), text(20, 30, title, 18, bold=True),
           text(20, 51, subtitle, 12.5, MUTED), *parts, '</svg>']
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text('\n'.join(svg) + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def bars(name, title, subtitle, rows, maximum, label=210, width=760):
    """Horizontal bars. rows: (label, value, text at the end, colour)."""
    parts, y = [], 70
    scale = (width - label - 150) / maximum
    for caption, value, shown, color in rows:
        parts += [text(label - 10, y + 17, caption, 13, anchor='end'), rect(label, y, width - label - 150, 24, '#f3f4f6'),
                  rect(label, y, value * scale, 24, color), text(label + value * scale + 8, y + 17, shown, 13, bold=True)]
        y += 36
    save(name, width, y + 12, title, subtitle, parts)


def donut(name, title, subtitle, rows):
    total = sum(v for _, v, _ in rows)
    cx, cy, r, parts, angle = 160, 205, 105, [], -math.pi / 2
    for _, value, color in rows:
        sweep = value / total * 2 * math.pi
        x1, y1 = cx + r * math.cos(angle), cy + r * math.sin(angle)
        x2, y2 = cx + r * math.cos(angle + sweep), cy + r * math.sin(angle + sweep)
        parts.append(f'<path d="M {x1:.2f} {y1:.2f} A {r} {r} 0 {int(sweep > math.pi)} 1 {x2:.2f} {y2:.2f}" '
                     f'fill="none" stroke="{color}" stroke-width="46"/>')
        angle += sweep
    parts += [text(cx, cy, f'${total:,.0f}', 24, anchor='middle', bold=True), text(cx, cy + 20, 'quoted', 12, MUTED, 'middle')]
    for i, (caption, value, color) in enumerate(rows):
        y = 100 + 34 * i
        parts += [rect(330, y - 12, 14, 14, color, 3), text(354, y, caption, 13.5),
                  text(730, y, f'${value:,.2f}  ({value / total:.0%})', 13.5, MUTED, 'end')]
    save(name, 760, 345, title, subtitle, parts)


def main():
    bars('chart-obstacle-laps.svg', 'Obstacle rounds on the car, 12 Nov 2026: time of each lap',
         'Seconds. Round 00:02 had no parking lot; rounds 00:51 and 01:22 left the lot and parked partly. No judge.',
         [('00:02  lap 1', 36.2, '36.2 s', PURPLE), ('lap 2', 33.1, '33.1 s', PURPLE), ('lap 3', 33.8, '33.8 s', PURPLE),
          ('00:51  lap 1 (with lot exit)', 33.6, '33.6 s', LILAC), ('lap 2', 27.2, '27.2 s', LILAC),
          ('lap 3', 34.4, '34.4 s', LILAC), ('01:22  lap 1 (with lot exit)', 34.3, '34.3 s', GREEN),
          ('lap 2', 26.8, '26.8 s', GREEN), ('lap 3', 25.1, '25.1 s', GREEN)], 40)
    bars('chart-lab.svg', 'Simulation lab: valid rounds out of 200 (real_v4 car model)',
         '50 fields, 2 directions, 2 noise seeds. Estimated by our rule judge; not rounds on the car.',
         [('Obstacle without parking', 195, '195 / 200  (123.5 s)', GREEN),
          ('Obstacle with parking', 127, '127 / 200  (159.5 s)', ORANGE)], 200)
    bars('chart-camera.svg', 'Why the strategy reads JPEG: frames that arrived each second',
         'Raspberry Pi 5 with 3 cores busy, 12 Nov 2026. The camera produced 27.6 frames per second.',
         [('Raw frames (691 KB)', 0.2, '0.2 fps', ORANGE), ('JPEG quality 90 (82 KB)', 27.6, 'all 27.6 fps', GREEN)], 27.6)
    bars('chart-pi-voltage.svg', 'One battery: lowest 5 V input of the Raspberry Pi (volts)',
         'Measured 8 Oct 2026. The Pi reports under-voltage below about 4.63 V. Bars start at 4.5 V.',
         [('Idle', 0.50, '5.00 V', GREEN), ('Motor pulses', 0.414, '4.914 V', GREEN),
          ('Node stack starting', 0.335, '4.835 V', GREEN), ('Under-voltage limit', 0.13, '4.63 V', ORANGE)], 0.55)
    bars('chart-turning.svg', 'Wheel speed needed at each driving speed (61 mm wheels)',
         'Revolutions per minute at the axle. With 1:1 gears the motor turns at the same speed (rated 450 rpm).',
         [('0.25 m/s  slowest it holds', 78, '78 rpm', GREY), ('0.30 m/s  Obstacle', 94, '94 rpm', PURPLE),
          ('0.64 m/s  Open corners', 200, '200 rpm', PURPLE), ('0.85 m/s  Open straights', 266, '266 rpm', PURPLE),
          ('Motor rating', 450, '450 rpm', ORANGE)], 450)
    donut('chart-cost.svg', 'Cost of the car, quotes of 11 Nov 2026 (US$)',
          'Before shipping and taxes. Includes four battery packs; one is in the car.',
          [('Raspberry Pi 5, 8 GB', 200.00, PURPLE), ('LD19 LiDAR', 100.00, GREEN), ('RRC Lite controller', 40.00, ORANGE),
           ('Camera', 35.00, '#0969da'), ('4 battery packs', 34.00, LILAC), ('Motor and servo', 16.63, '#bf3989'),
           ('Sensor, button and wires', 15.92, GREY)])


if __name__ == '__main__':
    main()
