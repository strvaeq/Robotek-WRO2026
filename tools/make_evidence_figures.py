#!/usr/bin/env python3
"""Draws figures from recorded data and measurements of the car: power logs and the power budget.

    python3 tools/make_evidence_figures.py
"""
import csv
import json
import math
import pathlib

from make_charts import FONT, GREEN, GREY, GRID, INK, LILAC, MUTED, ORANGE, OUT, PURPLE, bars, rect, save, text

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROUND = ROOT / 'other/evidence/rounds/2026-11-12_0122_full-round/events.jsonl'
RED, BLUE = '#cf222e', '#0969da'


def line(x1, y1, x2, y2, color=INK, width=1.5, dash=''):
    extra = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{extra}/>'


def power_logs():
    """Return one dict per log with the samples of the Pi input and of the battery."""
    logs = []
    for path in sorted((ROOT / 'other/power-logs').glob('*.csv')):
        log = {'name': path.stem, 'pi_5v': [], 'battery_v': [], 'throttled': set()}
        with path.open(encoding='utf-8') as handle:
            for row in csv.DictReader(handle):
                if row['source'] == 'throttled':
                    log['throttled'].add(row['value'])
                else:
                    log[row['source']].append(float(row['value']))
        logs.append(log)
    return logs


def power_figure():
    logs = power_logs()
    samples = sum(len(log['pi_5v']) for log in logs)
    lowest = min(min(log['pi_5v']) for log in logs)
    flags = set().union(*(log['throttled'] for log in logs))
    parts, left, top, width, height = [], 70, 80, 650, 250
    low, high = 4.55, 5.10

    def y(volts):
        return top + height - (volts - low) / (high - low) * height

    for tick in (4.6, 4.7, 4.8, 4.9, 5.0, 5.1):
        parts += [line(left, y(tick), left + width, y(tick), GRID, 1), text(left - 8, y(tick) + 4, f'{tick:.1f} V', 12, MUTED, 'end')]
    parts += [line(left, y(4.63), left + width, y(4.63), ORANGE, 2, '7 4'),
              text(left + width, y(4.63) - 7, 'under-voltage threshold, about 4.63 V', 12, ORANGE, 'end')]
    step = width / len(logs)
    for i, log in enumerate(logs):
        x = left + step * (i + 0.5)
        values = log['pi_5v']
        mean = sum(values) / len(values)
        parts += [line(x, y(min(values)), x, y(max(values)), LILAC, 10),
                  f'<circle cx="{x:.1f}" cy="{y(mean):.1f}" r="5" fill="{PURPLE}"/>',
                  text(x, y(min(values)) + 17, f'{min(values):.2f}', 11.5, INK, 'middle'),
                  text(x, top + height + 20, f'{log["name"][9:11]}:{log["name"][11:13]}', 11.5, MUTED, 'middle')]
        if log['battery_v']:
            battery = sum(log['battery_v']) / len(log['battery_v'])
            parts.append(text(x, top + height + 38, f'{battery:.2f} V', 11.5, GREEN, 'middle'))
    parts += [text(left - 8, top + height + 20, 'log (UTC)', 11.5, MUTED, 'end'),
              text(left - 8, top + height + 38, 'battery', 11.5, GREEN, 'end')]
    save('chart-power-logs.svg', 760, 385, 'Raspberry Pi 5 V input in 10 logs on the car, 8 Oct 2026',
         f'{samples:,} samples. Lowest: {lowest:.3f} V. Throttle flags seen: {", ".join(sorted(flags))}. '
         'Bar: lowest to highest; dot: mean. Motor on the old TB6612FNG driver.', parts)
    return {'logs': len(logs), 'samples': samples, 'lowest': lowest, 'flags': flags}


def v12_figure():
    """Power of the Raspberry Pi rails on version 12 with the whole stack running and waiting for Start."""
    with (ROOT / 'other/power-logs/v12/20261125-waiting-for-start.csv').open(encoding='utf-8') as handle:
        rows = [(float(r['t_s']), float(r['pi_input_v']), float(r['pi_rails_w'])) for r in csv.DictReader(handle)]
    end = rows[-1][0]
    parts = []
    for top, height, column, low, high, unit, colour, label in (
            (85, 130, 2, 0.0, 9.0, 'W', PURPLE, 'Power of the Pi rails'),
            (255, 90, 1, 4.6, 5.2, 'V', GREEN, '5 V input of the Pi')):
        left, width = 70, 650
        values = [r[column] for r in rows]

        def y(v, top=top, height=height, low=low, high=high):
            return top + height - (v - low) / (high - low) * height

        for k in range(4):
            tick = low + (high - low) * k / 3
            parts += [line(left, y(tick), left + width, y(tick), GRID, 1),
                      text(left - 8, y(tick) + 4, f'{tick:.1f} {unit}', 12, MUTED, 'end')]
        points = ' '.join(f'{left + r[0] / end * width:.1f},{y(r[column]):.1f}' for r in rows)
        parts += [f'<polyline points="{points}" fill="none" stroke="{colour}" stroke-width="1.6"/>',
                  text(left, top - 8, f'{label}: mean {sum(values) / len(values):.2f} {unit}, lowest {min(values):.2f}, '
                       f'highest {max(values):.2f}', 12.5, INK, bold=True)]
    parts += [line(70, 255 + 90 - (4.63 - 4.6) / 0.6 * 90, 720, 255 + 90 - (4.63 - 4.6) / 0.6 * 90, ORANGE, 2, '7 4'),
              text(720, 362, f'{end:.0f} s', 12, MUTED, 'end'), text(70, 362, '0 s', 12, MUTED)]
    save('chart-power-v12.svg', 760, 378, 'Version 12, measured on the car on 25 Nov 2026',
         f'{len(rows)} samples. LiDAR, camera, gyroscope and strategy running, waiting for Start, motor stopped. Throttle: none.',
         parts)


def round_figure():
    events = [json.loads(raw) for raw in ROUND.read_text(encoding='utf-8').splitlines()]
    end = next(e for e in events if e['event'] == 'round')
    total = next(e for e in events if e['event'] == 'done')['t']
    left, width, parts = 120, 610, []

    def x(t):
        return left + t / total * width

    start = 0.0
    for number, seconds in enumerate(end['laps'], 1):
        parts += [rect(x(start), 80, x(start + seconds) - x(start) - 2, 30, (PURPLE, '#8250df', LILAC)[number - 1]),
                  text((x(start) + x(start + seconds)) / 2, 100, f'lap {number}: {seconds:.1f} s', 13, '#ffffff' if number < 3 else INK, 'middle', True)]
        start += seconds
    parts.append(text(left - 12, 100, 'Laps', 13, INK, 'end'))
    passes = [e for e in events if e['event'] == 'sign_passed']
    for row, colour, label in ((145, 'red', 'Red signs'), (180, 'green', 'Green signs')):
        parts += [text(left - 12, row + 5, label, 13, INK, 'end'), line(left, row, left + width, row, GRID, 1)]
        for e in passes:
            if e['colour'] == colour:
                parts.append(f'<circle cx="{x(e["t"]):.1f}" cy="{row}" r="7" fill="{RED if colour == "red" else GREEN}"/>')
    recovers = [e for e in events if e['event'] == 'recover']
    parts += [text(left - 12, 220, 'Recoveries', 13, INK, 'end'), line(left, 215, left + width, 215, GRID, 1)]
    parts += [rect(x(e['t']) - 5, 208, 10, 14, ORANGE, 2) for e in recovers if e.get('t') is not None]
    for tick in range(0, int(total) + 1, 15):
        parts += [line(x(tick), 232, x(tick), 238, MUTED, 1), text(x(tick), 253, f'{tick} s', 12, MUTED, 'middle')]
    good = sum(e['ok'] for e in passes)
    save('chart-round-0122.svg', 760, 272, 'One real Obstacle round, second by second (12 Nov 2026, 01:22)',
         f'Drawn from the log of the car. {good} of {len(passes)} sign passes on the correct side; DONE at {total:.1f} s. '
         '5 recoveries, at 3 moments. No judge.', parts)


def torque_figure():
    # Hiwonder product page of the JGA27-310R20: stall torque >= 1.0 kg*cm with its 1:20 gearbox.
    stall = 1.0 * 0.0980665
    radius, mass = 0.0305, 1.5
    rolling = 0.03 * mass * 9.81 * radius                  # rolling coefficient assumed
    hard = rolling + mass * 1.0 * radius                   # plus 1 m/s2 of acceleration
    bars('chart-torque.svg', 'Torque at the rear axle: what the motor has and what the car needs (N·m)',
         'Motor: stall torque, at least 1.0 kg·cm (Hiwonder). Need: 1.5 kg, 61 mm wheels, rolling coefficient 0.03 (assumed).',
         [('Need: rolling', rolling, f'{rolling:.3f}', GREY), ('Need: rolling + 1 m/s²', hard, f'{hard:.3f}', PURPLE),
          ('Have: gears 54:30 (old)', stall / 1.8, f'{stall / 1.8:.3f}  less than the need', ORANGE),
          ('Have: gears 1:1 (now)', stall, f'{stall:.3f}: {stall / hard:.1f}x the need', GREEN)], 0.11)


# 5 V rail, amperes: (label, value, kind of source)
BUDGET_5V = [('Raspberry Pi 5, full load', 1.76, 'third-party measurement, 8.8 W'),
             ('LD19 / STL-19P LiDAR', 0.29, 'seller documentation'),
             ('Camera, running', 0.25, 'community measurements'),
             ('RRC Lite, USB side', 0.14, 'USB descriptor, read on our car'),
             ('VL53L0X, peak', 0.04, 'ST forum / seller')]


def budget_figure():
    total = sum(v for _, v, _ in BUDGET_5V)
    rows = [(label, value, f'{value:.2f} A  ({source})', PURPLE) for label, value, source in BUDGET_5V]
    rows += [('Total, without the servo', total, f'{total:.2f} A', GREEN), ('Limit of the 5 V output', 5.0, '5.00 A', ORANGE)]
    bars('chart-power-budget.svg', 'Power budget of the 5 V rail (estimate for design, not a measurement)',
         'Amperes. High-side values for each part, added as if all peaked together.', rows, 5.0, label=200, width=900)


def sensor_figure():
    """Side and top view of what the LiDAR and the camera see. Lengths in mm."""
    lidar_x, lidar_z, camera_x, camera_z = 127.3, 30.0, 55.8, 142.0
    pitch, hfov = 0.14, 1.78
    vfov = 2 * math.atan(math.tan(hfov / 2) * 576 / 1024)
    low, up = pitch + vfov / 2, vfov / 2 - pitch
    near = camera_z / math.tan(low)
    parts = [text(20, 82, 'Side view', 14, bold=True)]
    scale, ox, floor = 0.52, 140, 285

    def sx(mm):
        return ox + mm * scale

    def sz(mm):
        return floor - mm * scale

    parts += [line(40, floor, 870, floor, INK, 2), rect(sx(-86), sz(112), 233 * scale, 100 * scale, '#eadcf8', 8),
              text(sx(10), sz(60), 'Sami', 13, PURPLE, 'middle', True)]
    reach, ceiling = 1150, 340                       # the drawing is cut 340 mm above the floor
    corner = (ceiling - camera_z) / math.tan(up)
    parts += [f'<path d="M {sx(camera_x):.0f} {sz(camera_z):.0f} L {sx(camera_x + corner):.0f} {sz(ceiling):.0f} '
              f'L {sx(camera_x + reach):.0f} {sz(ceiling):.0f} L {sx(camera_x + reach):.0f} {floor} '
              f'L {sx(camera_x + near):.0f} {floor} Z" fill="{BLUE}" opacity="0.10"/>',
              line(sx(camera_x), sz(camera_z), sx(camera_x + near), floor, BLUE, 1.5),
              line(sx(camera_x), sz(camera_z), sx(camera_x + corner), sz(ceiling), BLUE, 1.5),
              line(sx(lidar_x), sz(lidar_z), sx(lidar_x + reach), sz(lidar_z), RED, 2),
              f'<circle cx="{sx(camera_x):.0f}" cy="{sz(camera_z):.0f}" r="5" fill="{BLUE}"/>',
              f'<circle cx="{sx(lidar_x):.0f}" cy="{sz(lidar_z):.0f}" r="5" fill="{RED}"/>',
              text(sx(camera_x) - 8, sz(camera_z) - 10, f'camera {camera_z:.0f} mm, 8° down', 12, BLUE, 'middle'),
              text(sx(lidar_x + 330), sz(lidar_z) - 6, 'LiDAR plane, 30 mm high', 12, RED),
              line(sx(camera_x + near), floor, sx(camera_x + near), floor + 14, BLUE, 1),
              text(sx(camera_x + near), floor + 28, f'floor visible from {near:.0f} mm ahead of the camera', 12, BLUE, 'start')]
    for distance, height, colour, label in ((780, 100, GREEN, 'sign 100 mm'), (1080, 100, INK, 'wall 100 mm')):
        parts += [rect(sx(distance), sz(height), 50 * scale if colour == GREEN else 8, height * scale, colour, 1),
                  text(sx(distance) + 8, sz(height) - 8, label, 12, INK, 'middle')]
    parts.append(text(20, 355, 'Top view', 14, bold=True))
    cx, cy, r = 330, 535, 150
    for half, colour, radius, label in ((math.radians(110), RED, r, 'LiDAR sector used: ±110°'),
                                         (hfov / 2, BLUE, r - 35, f'camera: {math.degrees(hfov):.0f}° wide')):
        x1, y1 = cx + radius * math.cos(-half), cy + radius * math.sin(-half)
        x2, y2 = cx + radius * math.cos(half), cy + radius * math.sin(half)
        parts.append(f'<path d="M {cx} {cy} L {x1:.0f} {y1:.0f} A {radius} {radius} 0 {int(2 * half > math.pi)} 1 {x2:.0f} {y2:.0f} Z" '
                     f'fill="{colour}" opacity="0.13" stroke="{colour}"/>')
    parts += [rect(cx - 62, cy - 24, 70, 48, '#eadcf8', 6), text(cx - 27, cy + 5, 'car →', 12, PURPLE, 'middle'),
              text(540, 450, 'Red: LiDAR sector used, ±110° (the chassis blocks the rest).', 13, RED),
              text(540, 476, f'Blue: camera, {math.degrees(hfov):.0f}° wide and {math.degrees(vfov):.0f}° tall.', 13, BLUE),
              text(540, 502, 'Behind the car the LiDAR is blind:', 13, INK),
              text(540, 522, 'the VL53L0X measures that distance.', 13, INK),
              text(540, 556, 'LiDAR plane below the 100 mm walls and signs,', 13, MUTED),
              text(540, 576, 'so both appear in every scan in range.', 13, MUTED)]
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 700" width="900" height="700" {FONT}>',
           rect(0, 0, 900, 700, '#ffffff', 10), text(20, 30, 'Where the sensors look on the field', 18, bold=True),
           text(20, 52, 'Camera height, tilt and field of view from the car profile; LiDAR plane from the CAD. Side view to scale.', 12.5, MUTED),
           *parts, '</svg>']
    (ROOT / 'schemes/sensor-geometry.svg').write_text('\n'.join(svg) + '\n', encoding='utf-8', newline='\n')
    print('wrote sensor-geometry.svg | vertical FOV %.1f deg, floor from %.0f mm' % (math.degrees(vfov), near))


def main():
    OUT.mkdir(exist_ok=True)
    print(power_figure())
    v12_figure()
    round_figure()
    torque_figure()
    budget_figure()
    sensor_figure()


if __name__ == '__main__':
    main()
