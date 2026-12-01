#!/usr/bin/env python3
"""Draws the Obstacle figures from the data of a real round: leaving the parking space, when each sign was found,
coloured and passed, and where the car passed it compared with the planned path.

    python3 tools/make_obstacle_figures.py
"""
import ast
import json

from make_charts import GREEN, GREY, GRID, INK, LILAC, MUTED, ORANGE, PURPLE, rect, save, text
from make_evidence_figures import RED, ROUND, line

CLEARANCE, HALF_CAR, HALF_SIGN, CLAMP = 0.18, 0.074, 0.025, 0.36     # metres, as in the strategy


def events():
    return [json.loads(raw) for raw in ROUND.read_text(encoding='utf-8').splitlines()]


def planned(colour, sign_lateral):
    """Lateral offset the strategy asks for next to a sign (+ is toward the island)."""
    offset = sign_lateral + (CLEARANCE + HALF_CAR) * (1 if colour == 'green' else -1)
    return max(-CLAMP, min(CLAMP, offset))


def lot_exit(log):
    pulses = []
    for e in log:
        if e['event'] == 'lot_exit':
            detail = ast.literal_eval(e['detail'])
            if detail['event'] == 'lot_exit_pulse':
                pulses.append((detail['pulse'], detail['heading'], e['t']))
    steps = ['L +0.25 s', 'R −0.30 s', 'L +0.25 s', 'R −0.30 s', 'L +0.25 s', 'R −0.30 s', 'straight −0.20 s']
    left, top, width, height, parts = 70, 75, 650, 220, []
    for tick in (0, 20, 40, 60, 80):
        y = top + height - tick / 85 * height
        parts += [line(left, y, left + width, y, GRID, 1), text(left - 8, y + 4, f'{tick}°', 12, MUTED, 'end')]
    slot = width / len(pulses)
    for i, ((name, heading, _), step) in enumerate(zip(pulses, steps)):
        x = left + slot * i + 14
        bar = heading / 85 * height
        forward = name.endswith('FWD')
        parts += [rect(x, top + height - bar, slot - 28, bar, PURPLE if forward else LILAC),
                  text(x + (slot - 28) / 2, top + height - bar - 7, f'{heading:.1f}°', 13, INK, 'middle', True),
                  text(x + (slot - 28) / 2, top + height + 20, f'pulse {i + 1}', 12, INK, 'middle'),
                  text(x + (slot - 28) / 2, top + height + 38, step, 11.5, MUTED, 'middle')]
    parts += [rect(left, 352, 14, 14, PURPLE, 3), text(left + 20, 364, 'forward', 12.5),
              rect(left + 100, 352, 14, 14, LILAC, 3), text(left + 120, 364, 'reverse', 12.5),
              text(left + 215, 364, 'L = wheels away from the wall, R = toward it', 12.5, MUTED)]
    save('chart-lot-exit.svg', 760, 382, 'Leaving the parking lot: how far the car has turned after each pulse',
         f'Gyroscope heading recorded by the car, round of 12 Nov 01:22. Seven pulses, {pulses[-1][2]:.1f} s from Start.', parts)
    return [h for _, h, _ in pulses]


def sign_memory(log):
    seen, colour, passed, kind = {}, {}, {}, {}
    for e in log:
        if e['event'] in ('sign_seen', 'sign_colour', 'sign_passed'):
            seat = e['seat']
            if e.get('colour'):
                kind[seat] = e['colour']
                colour.setdefault(seat, e['t'])
            seen.setdefault(seat, e['t'])
            if e['event'] == 'sign_passed':
                passed.setdefault(seat, e['t'])
    seats = sorted(seen)
    left, width, parts, end = 100, 590, [], max(passed.values()) + 3

    def x(t):
        return left + t / end * width

    for tick in range(0, int(end) + 1, 10):
        parts += [line(x(tick), 74, x(tick), 74 + 40 * len(seats), GRID, 1),
                  text(x(tick), 90 + 40 * len(seats), f'{tick} s', 12, MUTED, 'middle')]
    for row, seat in enumerate(seats):
        y = 94 + 40 * row
        shade = RED if kind[seat] == 'red' else GREEN
        parts += [text(left - 12, y + 5, f'seat {seat}', 13, INK, 'end'),
                  line(x(seen[seat]), y, x(colour[seat]), y, GREY, 6),
                  line(x(colour[seat]), y, x(passed[seat]), y, shade, 6),
                  f'<circle cx="{x(seen[seat]):.1f}" cy="{y}" r="6" fill="#ffffff" stroke="{INK}" stroke-width="2"/>',
                  f'<circle cx="{x(colour[seat]):.1f}" cy="{y}" r="7" fill="{shade}"/>',
                  rect(x(passed[seat]) - 5, y - 9, 10, 18, INK, 2),
                  text(x(passed[seat]) + 12, y + 5, f'colour +{colour[seat] - seen[seat]:.1f} s', 12, MUTED)]
    base = 116 + 40 * len(seats)
    parts += [f'<circle cx="{left}" cy="{base}" r="6" fill="#ffffff" stroke="{INK}" stroke-width="2"/>',
              text(left + 14, base + 4, 'LiDAR files the sign', 12.5),
              f'<circle cx="{left + 180}" cy="{base}" r="7" fill="{GREEN}"/>', text(left + 194, base + 4, 'camera gives the colour', 12.5),
              rect(left + 385, base - 9, 10, 18, INK, 2), text(left + 402, base + 4, 'car passes it (lap 1)', 12.5),
              line(left, base + 24, left + 30, base + 24, GREY, 6), text(left + 40, base + 28, 'position known, colour not yet', 12.5)]
    save('chart-sign-memory.svg', 830, base + 46, 'Why Sami needs a memory: position first, colour later',
         'The six signs of the real round of 12 Nov 01:22, lap 1. Seconds from Start.', parts)
    return {seat: colour[seat] - seen[seat] for seat in seats}


def sign_passes(log):
    passes = [e for e in log if e['event'] == 'sign_passed']
    seats = sorted({e['seat'] for e in passes})
    left, width, parts = 110, 640, []

    def x(lateral):                      # wall on the left of the picture, island on the right
        return left + (lateral + 0.5) / 1.0 * width

    for tick in (-0.4, -0.2, 0.0, 0.2, 0.4):
        parts += [line(x(tick), 92, x(tick), 92 + 46 * len(seats), GRID, 1),
                  text(x(tick), 108 + 46 * len(seats), f'{tick * 100:+.0f} cm', 12, MUTED, 'middle')]
    parts += [text(x(-0.5), 82, '◀ outer wall', 12.5, MUTED, bold=True), text(x(0), 82, 'lane centre', 12.5, MUTED, 'middle'),
              text(x(0.5), 82, 'island ▶', 12.5, MUTED, 'end', True)]
    gaps, errors = [], []
    for row, seat in enumerate(seats):
        y = 116 + 46 * row
        mine = [e for e in passes if e['seat'] == seat]
        colour, sign = mine[0]['colour'], mine[0]['lateral']
        shade = RED if colour == 'red' else GREEN
        goal = planned(colour, sign)
        parts += [text(left - 14, y + 5, f'seat {seat}', 13, INK, 'end'),
                  rect(x(sign - HALF_SIGN), y - 15, 2 * HALF_SIGN * width, 30, shade, 3),
                  line(x(goal), y - 17, x(goal), y + 17, INK, 2, '4 3')]
        for e in mine:
            parts.append(f'<circle cx="{x(e["car_lateral"]):.1f}" cy="{y}" r="6" fill="{PURPLE}" fill-opacity="0.65"/>')
            gaps.append(abs(e['car_lateral'] - sign) - HALF_CAR - HALF_SIGN)
            errors.append(abs(e['car_lateral'] - goal))
    base = 134 + 46 * len(seats)
    parts += [rect(left, base - 9, 14, 18, RED, 2), rect(left + 18, base - 9, 14, 18, GREEN, 2), text(left + 40, base + 4, 'the sign', 12.5),
              line(left + 125, base - 10, left + 125, base + 10, INK, 2, '4 3'), text(left + 136, base + 4, 'planned offset (formula)', 12.5),
              f'<circle cx="{left + 345}" cy="{base}" r="6" fill="{PURPLE}"/>',
              text(left + 358, base + 4, 'where the car was, each pass', 12.5)]
    good = sum(e['ok'] for e in passes)
    save('chart-sign-passes.svg', 800, base + 28, 'Where Sami passed each sign: red on its right, green on its left',
         f'{good} of {len(passes)} passes on the correct side. Closest estimated gap between car and sign: {min(gaps) * 100:.0f} cm. '
         'Positions from the car’s own localisation.', parts)
    return {'passes': len(passes), 'correct': good, 'min_gap_cm': round(min(gaps) * 100, 1),
            'median_error_cm': round(sorted(errors)[len(errors) // 2] * 100, 1), 'max_error_cm': round(max(errors) * 100, 1)}


def main():
    log = events()
    print('lot exit headings', lot_exit(log))
    print('colour delay (s)', {k: round(v, 2) for k, v in sign_memory(log).items()})
    print('passes', sign_passes(log))


if __name__ == '__main__':
    main()
