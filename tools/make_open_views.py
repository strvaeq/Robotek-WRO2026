#!/usr/bin/env python3
""""Sami's view" in the Open: how the car decides when to turn.

It runs a round in the fast lab with the car's own decision code and draws, for one corner, what the LiDAR sees,
the two distances the program uses and the three questions it asks. The position of the car in the drawing comes
from the simulator: Sami does not know it.

    python3 tools/make_open_views.py            # needs numpy, pillow, pyyaml and ffmpeg
"""
import math
import pathlib
import subprocess
import tempfile
from dataclasses import fields

import yaml
from PIL import Image, ImageDraw

from make_mind_views import CAR_SCALE, INK, MUTED, PURPLE, ROOT, font, paste_sami             # this also puts src/ on the path

from robotek_common import vehicle
from robotek_evaluation import open_lab
from robotek_open.v5.mission import Params, OpenMission
from robotek_open.v5.scene import scan_arrays, scene_from_scan

OUT = ROOT / 'other/media/open'
PROFILE = ROOT / 'src/OPEN_CHALLENGE/robotek_open/config/car_picam.yaml'
SIZE, PANEL, SPAN = 560, 290, 3.15
BLUE, ORANGE, GREEN, RED = (9, 105, 218), (219, 109, 40), (31, 157, 85), (214, 40, 57)


def car_params():
    values = yaml.safe_load(PROFILE.read_text(encoding='utf-8'))['strategy']['ros__parameters']
    names = {f.name for f in fields(Params)}
    return Params(**{k: v for k, v in values.items() if k in names})


class Adapter:
    """The few methods the lab calls, wired to the mission as the ROS node does it."""

    def __init__(self, log):
        self.mission = OpenMission(car_params())
        self.log, self.scan, self.scene, self.gyro, self.camera, self.time = log, None, None, 0.0, 0, None
        self.points = []

    def on_scan(self, scan):
        first, self.scan = self.scan is None, scan
        self.scene = scene_from_scan(scan, self.mission.forward_yaw, self.mission.direction or 'ccw')
        angles, ranges, ok = scan_arrays(scan)
        self.points = [(a, r) for a, r, good in zip(angles, ranges, ok) if good and r < 3.5]
        stamp = scan.header.stamp.sec + scan.header.stamp.nanosec * 1e-9
        if first:
            self.mission.request_start()
            self.time = stamp
        return first

    def on_imu(self, now, gyro_z):
        self.gyro = gyro_z

    def on_camera(self, direction):
        self.camera = direction

    def control(self, dt, camera_age):
        speed, steer = self.mission.step(dt, self.scene, self.gyro, self.camera)
        self.time += dt
        m = self.mission
        if m.state == 'RUN' and self.time >= len(self.log) * 0.1:
            inner, island_open = m.island_side(self.scene)
            checks = m.turn_checks(self.scene, island_open)
            self.log.append(dict(t=self.time, points=self.points, front=m.front, inner=inner, travelled=m.travelled,
                                 arc=m.arc, corners=m.completed, checks=checks, forward=m.forward_yaw,
                                 sign=1.0 if m.direction == 'ccw' else -1.0, speed=speed, hits=m._hits))
        return speed, steer

    label = property(lambda self: self.mission.label)
    turns = property(lambda self: self.mission.completed)
    done = property(lambda self: self.mission.state == 'STOP')
    stop_label = property(lambda self: self.mission.label)


def record():
    log = []
    world = open_lab.World(open_lab.FIELDS / 'square100.sdf')
    result = open_lab.run_round(world, 'ccw', lambda: Adapter(log), seed=0, trace=True)
    for frame in log:
        row = min(result['rows'], key=lambda r: abs(r['sim_time'] - frame['t']))
        frame['pose'] = (row['x_gt'], row['y_gt'], row['yaw_gt'])
    return world, log, result


def draw(world, f, title, words):
    k = 2
    image = Image.new('RGB', (SIZE * k, (SIZE + PANEL) * k), (255, 255, 255))
    pen = ImageDraw.Draw(image, 'RGBA')

    def at(x, y):
        return ((x + SPAN / 2) / SPAN * SIZE * k, (SPAN / 2 - y) / SPAN * SIZE * k)

    pen.rectangle([0, 0, SIZE * k, SIZE * k], fill=(246, 248, 250))
    for x0, x1, y0, y1 in world.boxes:
        pen.rectangle([at(x0, y1), at(x1, y0)], fill=(55, 60, 68))
    x, y, th = f['pose']
    lx, ly = x + vehicle.LIDAR_OFFSET_X * math.cos(th), y + vehicle.LIDAR_OFFSET_X * math.sin(th)
    for angle, r in f['points']:
        px, py = at(lx + r * math.cos(th + angle), ly + r * math.sin(th + angle))
        pen.ellipse([px - 3, py - 3, px + 3, py + 3], fill=BLUE)

    def ray(bearing, length, colour, label, shift):
        if not math.isfinite(length):
            return
        end = (lx + length * math.cos(th + bearing), ly + length * math.sin(th + bearing))
        pen.line([at(lx, ly), at(*end)], fill=colour, width=6)
        mx, my = at((lx + end[0]) / 2, (ly + end[1]) / 2)
        text = f'{label} {length:.2f} m'
        width = pen.textlength(text, font=font(24, True))
        pen.rounded_rectangle([mx + shift[0] - 8, my + shift[1] - 18, mx + shift[0] + width + 8, my + shift[1] + 18],
                              8, fill=(255, 255, 255, 235), outline=colour, width=2)
        pen.text((mx + shift[0], my + shift[1]), text, font=font(24, True), fill=colour, anchor='lm')

    ray(f['forward'], f['front'], ORANGE, 'front', (-200, -45))
    ray(f['sign'] * math.pi / 2, f['inner'], GREEN, 'inner wall', (-330, 45))

    def corner(forward, left):
        return at(x + forward * math.cos(th) - left * math.sin(th), y + forward * math.sin(th) + left * math.cos(th))

    front, rear, side = vehicle.OUTLINE_FRONT, -vehicle.OUTLINE_REAR, vehicle.OUTLINE_HALF_WIDTH
    paste_sami(image, corner((front + rear) / 2, 0), th, (front - rear) * CAR_SCALE / SPAN * SIZE * k)

    top = SIZE * k
    pen.text((24, top + 14), title, font=font(46, True), fill=INK)
    pen.text((SIZE * k - 24, top + 28), f"t = {f['t']:.1f} s", font=font(30), fill=MUTED, anchor='ra')
    for row, sentence in enumerate(words):
        pen.text((24, top + 90 + 54 * row), sentence, font=font(37), fill=INK)
    if f['arc']:
        pen.rounded_rectangle([24, top + 240, SIZE * k - 24, top + 420], 14, fill=(238, 232, 252))
        pen.text((SIZE * k / 2, top + 330), 'TURNING: wheels at full lock', font=font(48, True), fill=PURPLE, anchor='mm')
    else:
        names = [f"Driven 0.25 m since last corner?  ({f['travelled']:.2f} m)",
                 f"Front wall 1.19 m or closer?  ({f['front']:.2f} m)",
                 'Has the inner wall ended?']
        for row, (name, yes) in enumerate(zip(names, f['checks'])):
            yy = top + 228 + 68 * row
            pen.ellipse([24, yy, 64, yy + 40], fill=GREEN if yes else (190, 195, 202))
            mark = [(33, 21), (41, 29), (56, 12)] if yes else [(36, 20), (52, 20)]          # a tick, or a dash
            pen.line([(mx, yy + my) for mx, my in mark], fill=(255, 255, 255), width=6, joint='curve')
            pen.text((80, yy - 5), name, font=font(37), fill=INK)
    legend = [(BLUE, 'LiDAR returns'), (ORANGE, 'distance ahead'), (GREEN, 'distance to inner wall')]
    xx = 24
    for colour, name in legend:
        pen.ellipse([xx, top + 502, xx + 22, top + 524], fill=colour)
        pen.text((xx + 30, top + 492), name, font=font(31), fill=MUTED)
        xx += 56 + pen.textlength(name, font=font(31))
    return image.resize((SIZE, SIZE + PANEL), Image.LANCZOS)


def main():
    world, log, result = record()
    # the second corner: the first one starts too close to Start to show the approach
    begin = next(i for i, f in enumerate(log) if f['arc'] and f['corners'] == 1)
    first = next(i for i, f in enumerate(log) if f['corners'] == 1 and not f['arc'])
    end = next(i for i in range(begin, len(log)) if not log[i]['arc'])
    approach = first + max(0, (begin - first) * 2 // 3)
    middle = (begin + end) // 2
    texts = [
        ('1 · Straight: not yet', ['Hold the heading and the gap.', 'At least one answer is still "no".']),
        ('2 · Three times yes: turn', ['All answers are "yes" at once.', 'The goal heading changes by 90°.']),
        ('3 · The arc', ['The gyroscope measures the turn.', '17° before the goal, it lets go.']),
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    # picture 2 is the first instant of the arc, drawn with the answers that started it
    started = dict(log[begin], arc=False, checks=(True, True, True), travelled=log[begin - 1]['travelled'],
                   forward=log[begin - 1]['forward'])      # the front distance is still the one of the old straight
    stills = [draw(world, f, *texts[n]) for n, f in enumerate((log[approach], started, log[middle]))]
    sheet = Image.new('RGB', (SIZE * 3 + 24, SIZE + PANEL), (200, 200, 205))
    for n, still in enumerate(stills):
        sheet.paste(still, (n * (SIZE + 12), 0))
    sheet.save(OUT / 'corner-moments.png', optimize=True)
    with tempfile.TemporaryDirectory() as folder:
        chosen = range(first, min(end + 8, len(log)))
        for n, i in enumerate(chosen):
            f = log[i]
            part = 0 if i < begin else (2 if f['arc'] else None)
            words = texts[part] if part is not None else ('4 · Next straight', ['The corner is counted.', 'The three answers start again.'])
            draw(world, f, *words).save(f'{folder}/{n:04d}.png')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', '4', '-i', f'{folder}/%04d.png', '-vf',
                        'tpad=stop_mode=clone:stop_duration=2,split[a][b];[a]palettegen=max_colors=64[p];'
                        '[b][p]paletteuse=dither=none', str(OUT / 'corner.gif')], check=True)
    print('round:', {k: result.get(k) for k in ('valid', 'time', 'end')}, '| approach, turn, arc at',
          [round(log[i]['t'], 1) for i in (approach, begin, middle)], '| checks before turning', log[begin - 1]['checks'],
          '| frames', len(chosen))


if __name__ == '__main__':
    main()
