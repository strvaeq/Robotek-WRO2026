#!/usr/bin/env python3
"""
"Sami's view": pictures of what the Obstacle program knows at each moment.

It runs a round in the fast lab with the same decision code as the car, saves what the program remembers (LiDAR
points, signs and planned path) and draws it from above. Only the dashed squares, where the signs really are, are
unknown to Sami.

    python3 tools/make_mind_views.py            # needs numpy, opencv, pillow and ffmpeg

It writes other/media/obstacle/mind-moments.png and mind-grey-to-colour.gif. With --video it cuts pictures from
videos/simulation-run.mp4 instead.
"""
import argparse
import math
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
for package in ('robotek_common', 'robotek_course', 'OBSTACLE_CHALLENGE/robotek_obstacle_v3', 'OPEN_CHALLENGE/robotek_open',
                'robotek_evaluation'):
    sys.path.insert(0, str(ROOT / 'src' / package))

from PIL import Image, ImageDraw, ImageFont                                      # noqa: E402

from robotek_common import vehicle                                               # noqa: E402
from robotek_evaluation import obstacle_lab                                      # noqa: E402
from robotek_obstacle_v3 import scene                                            # noqa: E402
from robotek_obstacle_v3.car import LIDAR_OFFSET_X                               # noqa: E402
from robotek_obstacle_v3.mission import SEAT_HITS                                # noqa: E402

OUT = ROOT / 'other/media/obstacle'
SIZE, PANEL = 560, 190                     # pixels of the field and of the text under it (before 2x smoothing)
SPAN = 3.15                                # metres shown
COLOURS = {'red': (214, 40, 57), 'green': (31, 157, 85), None: (130, 135, 145)}
PURPLE, INK, MUTED = (111, 66, 193), (31, 35, 40), (101, 109, 118)


def record(layout, seed):
    """Run one counter-clockwise round and keep a snapshot of the strategy after every control tick."""
    frames, seen = [], []
    with tempfile.TemporaryDirectory() as base:
        folder = obstacle_lab.make_field(base, layout, 'ccw', False)
        world = obstacle_lab.World(folder)
        factory = obstacle_lab.make_strategy('robotek_obstacle_v3.strategy:Strategy', False)

        def build():
            strategy = factory()
            control, on_signs = strategy.control, strategy.on_signs

            def spy_signs(observations, stamp):
                seen[:] = [dict(o) for o in observations]
                on_signs(observations, stamp)

            def spy_control(now, dt):
                speed, steer = control(now, dt)
                mission = strategy.mission
                if mission.state == 'RUN' and mission._scan is not None and len(frames) * 0.1 <= now:
                    frames.append(snapshot(now, mission, seen))
                return speed, steer

            strategy.control, strategy.on_signs = spy_control, spy_signs
            return strategy

        obstacle_lab.run_round(folder, build, seed=seed, tmax=60.0)
    return world, frames


def snapshot(now, mission, seen):
    x, y, th = mission.pose
    scan = mission._scan
    lx, ly = x + LIDAR_OFFSET_X * math.cos(th), y + LIDAR_OFFSET_X * math.sin(th)
    hits = [(lx + r * math.cos(th + scan.angle_min + i * scan.angle_increment),
             ly + r * math.sin(th + scan.angle_min + i * scan.angle_increment))
            for i, r in enumerate(scan.ranges) if math.isfinite(r) and r < 3.5]
    seats = {}
    for key, (lateral, votes, count) in mission._seats.items():
        if count >= SEAT_HITS:
            px, py, _ = scene.lane_pose(key / 2.0)
            nx, ny = scene.lane_normal(key / 2.0)
            seats[key] = (px + lateral * nx, py + lateral * ny, max(votes, key=votes.get) if votes else None)
    line = [mission._point(mission.phi + 0.05 * i) for i in range(41)]
    return dict(t=now, pose=(x, y, th), lidar=(lx, ly), hits=hits, seats=seats, line=line, phi=mission.phi,
                seen=sorted({o['color'] for o in seen}), pillar=mission.pillar)


SPRITE = ROOT / 'v-photos/version-12/sami-top-sprite.png'     # a real photo of Sami from above, nose up
CAR_SCALE = 1.55                           # drawn a little larger than its footprint, so it can be recognised


def paste_sami(image, centre, heading, length):
    """Paste the photo of Sami at ``centre`` (pixels), pointing along ``heading`` (rad, 0 = right), ``length`` px long."""
    car = Image.open(SPRITE).convert('RGBA')
    car = car.resize((max(1, round(car.width * length / car.height)), max(1, round(length))), Image.LANCZOS)
    car = car.rotate(math.degrees(heading) - 90, resample=Image.BICUBIC, expand=True)
    image.paste(car, (round(centre[0] - car.width / 2), round(centre[1] - car.height / 2)), car)


def font(size, bold=False):
    for name in (('segoeuib.ttf', 'DejaVuSans-Bold.ttf') if bold else ('segoeui.ttf', 'DejaVuSans.ttf')):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw(world, frame, title, words, before=None):
    """One picture: the field from above with what Sami knows, and a short text under it."""
    k = 2                                                   # draw at 2x, then shrink: smooth edges
    image = Image.new('RGB', (SIZE * k, (SIZE + PANEL) * k), (255, 255, 255))
    pen = ImageDraw.Draw(image, 'RGBA')

    def at(x, y):
        return ((x + SPAN / 2) / SPAN * SIZE * k, (SPAN / 2 - y) / SPAN * SIZE * k)

    pen.rectangle([0, 0, SIZE * k, SIZE * k], fill=(246, 248, 250))
    for (x0, x1, y0, y1), kind in zip(world.wall_boxes, world.kinds):
        pen.rectangle([at(x0, y1), at(x1, y0)], fill=(55, 60, 68))
    x, y, th = frame['pose']

    # the camera: a wedge as wide as its field of view, as far as it reports colours in the lab
    cx, cy = x + vehicle.CAMERA_OFFSET_X * math.cos(th), y + vehicle.CAMERA_OFFSET_X * math.sin(th)
    middle, half = th + vehicle.REAL_CAMERA_YAW, vehicle.REAL_CAMERA_HFOV / 2
    reach = obstacle_lab.CAMERA_RANGE
    wedge = [at(cx, cy)] + [at(cx + reach * math.cos(middle + half * (i / 12 - 1)),
                               cy + reach * math.sin(middle + half * (i / 12 - 1))) for i in range(25)]
    pen.polygon(wedge, fill=(255, 196, 0, 55), outline=(214, 150, 0, 200))

    # the LiDAR: every return of the last scan
    for hx, hy in frame['hits']:
        px, py = at(hx, hy)
        pen.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(9, 105, 218))

    for pillar in world.pillars:                            # where the signs really are (Sami does not know this)
        (ax, ay), (bx, by) = at(pillar['x'] - .045, pillar['y'] + .045), at(pillar['x'] + .045, pillar['y'] - .045)
        for i in range(0, int(bx - ax), 10):
            for yy in (ay, by):
                pen.line([ax + i, yy, min(ax + i + 5, bx), yy], fill=(140, 140, 140), width=2)
        for i in range(0, int(by - ay), 10):
            for xx in (ax, bx):
                pen.line([xx, ay + i, xx, min(ay + i + 5, by)], fill=(140, 140, 140), width=2)

    if before is not None:                                  # the line Sami had planned before it knew the colour
        points = [at(*p) for p in before]
        for a, b in zip(points[::2], points[1::2]):
            pen.line([a, b], fill=(90, 96, 106, 255), width=5)
    pen.line([at(*p) for p in frame['line']], fill=PURPLE + (255,), width=7, joint='curve')

    for sx, sy, colour in frame['seats'].values():          # what Sami remembers
        px, py = at(sx, sy)
        pen.ellipse([px - 15, py - 15, px + 15, py + 15], fill=COLOURS[colour], outline=(255, 255, 255), width=3)
        if colour is None:
            pen.text((px, py - 2), '?', font=font(24, True), fill=(255, 255, 255), anchor='mm')

    def corner(forward, left):
        return at(x + forward * math.cos(th) - left * math.sin(th), y + forward * math.sin(th) + left * math.cos(th))

    front, rear, side = vehicle.OUTLINE_FRONT, -vehicle.OUTLINE_REAR, vehicle.OUTLINE_HALF_WIDTH
    middle = (front + rear) / 2
    paste_sami(image, corner(middle, 0), th, (front - rear) * CAR_SCALE / SPAN * SIZE * k)

    top = SIZE * k
    pen.text((24, top + 14), title, font=font(46, True), fill=INK)
    pen.text((SIZE * k - 24, top + 28), f"t = {frame['t']:.1f} s", font=font(30), fill=MUTED, anchor='ra')
    for row, sentence in enumerate(words):
        pen.text((24, top + 90 + 54 * row), sentence, font=font(37), fill=INK)
    if before is not None:
        pen.text((24, top + 206), 'Dotted grey: the route before the colour was known.', font=font(34), fill=MUTED)
    legend = [((9, 105, 218), 'LiDAR'), ((214, 160, 0), 'camera view'), (PURPLE, 'planned line'),
              (COLOURS[None], 'remembered sign')]
    lx = 24
    for colour, name in legend:
        pen.ellipse([lx, top + 310, lx + 22, top + 332], fill=colour)
        pen.text((lx + 30, top + 300), name, font=font(31), fill=MUTED)
        lx += 56 + pen.textlength(name, font=font(31))
    return image.resize((SIZE, SIZE + PANEL), Image.LANCZOS)


def in_view(frame, point):
    """True if the camera could report a sign there: inside its field of view and its range."""
    x, y, th = frame['pose']
    cx, cy = x + vehicle.CAMERA_OFFSET_X * math.cos(th), y + vehicle.CAMERA_OFFSET_X * math.sin(th)
    angle = scene.wrap(math.atan2(point[1] - cy, point[0] - cx) - th - vehicle.REAL_CAMERA_YAW)
    return abs(angle) < vehicle.REAL_CAMERA_HFOV / 2 and math.dist((cx, cy), point) < obstacle_lab.CAMERA_RANGE


def line_shift(old, new):
    """Largest distance from a point of the new line to the old one (m): how much the colour changed the plan."""
    return max(min(math.dist(a, b) for b in old) for a in new[:25])


def stories(frames):
    """Signs that were remembered without a colour first: (seconds without colour, key, first frame, colour frame)."""
    born, done, out = {}, set(), []
    for i, frame in enumerate(frames):
        for key, (_, _, colour) in frame['seats'].items():
            born.setdefault(key, (i, colour))
            if colour and key not in done:
                done.add(key)
                first, at_birth = born[key]
                if at_birth is None:
                    out.append((frame['t'] - frames[first]['t'], key, first, i))
    return out


VIDEO = ROOT / 'videos/simulation-run.mp4'
VIDEO_MOMENTS = ((16.1, '1 · Nothing filed yet', 'The camera shows floor and lines.'),
                 (16.6, '2 · Grey line: a sign, no colour', 'Only the LiDAR knows it is there.'),
                 (17.3, '3 · Green line: colour known', 'The camera boxes it in green.'))


def video_moment():
    """Three frames of the simulator video (camera above, LiDAR below) around the instant a colour arrives."""
    with tempfile.TemporaryDirectory() as folder:
        sheet = Image.new('RGB', (3 * 480 + 24, 880), (255, 255, 255))
        pen = ImageDraw.Draw(sheet)
        for n, (second, title, words) in enumerate(VIDEO_MOMENTS):
            x = n * 492
            parts = []
            for part, crop in (('camera', '216:174:421:12'), ('lidar', '216:178:421:214')):
                path = f'{folder}/{n}-{part}.png'
                subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(second), '-i', str(VIDEO), '-frames:v', '1',
                                '-vf', f'crop={crop},scale=480:-1:flags=lanczos', path], check=True)
                parts.append(Image.open(path).convert('RGB'))
            pen.text((x + 8, 6), title, font=font(26, True), fill=INK)
            pen.text((x + 8, 44), words, font=font(22), fill=MUTED)
            sheet.paste(parts[0], (x, 84))
            sheet.paste(parts[1], (x, 90 + parts[0].height))
            bottom = 90 + parts[0].height + parts[1].height
        sheet.crop((0, 0, sheet.width, bottom + 4)).save(OUT / 'sim-grey-to-colour.jpg', quality=90)
        pen = None
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '15.6', '-t', '2.4', '-i', str(VIDEO), '-vf',
                    'crop=216:388:421:12,scale=360:-1:flags=lanczos,setpts=3*PTS,fps=8,tpad=stop_mode=clone:stop_duration=1.5,'
                    'split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none',
                    str(OUT / 'sim-grey-to-colour.gif')], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    parser.add_argument('--layout', type=int, default=5)
    parser.add_argument('--seed', type=int, default=0)
    parser.add_argument('--list', action='store_true', help='only list the moments that could be drawn')
    parser.add_argument('--pick', type=int, default=0, help='which moment of the list')
    parser.add_argument('--video', action='store_true', help='only cut the pictures from the simulator video')
    args = parser.parse_args()
    if args.video:
        video_moment()
        return
    world, frames = record(args.layout, args.seed)
    found = [s for s in stories(frames) if s[0] >= 0.3]
    for n, (wait, key, first, got) in enumerate(found):
        shift = line_shift(frames[got - 1]['line'], frames[min(got + 2, len(frames) - 1)]['line'])
        print(n, f'line moves {shift * 100:.0f} cm;', f'seat {key}: no colour from {frames[first]["t"]:.1f} s to {frames[got]["t"]:.1f} s ({wait:.1f} s)',
              frames[got]['seats'][key][2], 'offset side')
    if args.list:
        return
    wait, key, first, got = found[args.pick]
    colour = frames[got]['seats'][key][2]
    side = 'its right (toward the wall)' if colour == 'red' else 'its left (toward the island)'
    # the moment the car is beside the sign
    sx, sy, _ = frames[got]['seats'][key]
    beside = min(range(got, min(got + 120, len(frames))),
                 key=lambda i: math.hypot(frames[i]['pose'][0] - sx, frames[i]['pose'][1] - sy))
    texts = [
        ('1 · Something is there', ['The LiDAR found something sign-sized.', 'The camera is not looking at it yet.']),
        ('2 · Now it has a colour', [f'The camera sees it: {colour.upper()}.', f'New line: pass on {side}.']),
        ('3 · Passing it', ['Sami follows the new line.', 'The sign stays in memory for the next laps.']),
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    # the first picture: the last instant before the colour in which the camera could not see the sign at all
    unseen = [i for i in range(first, got) if not in_view(frames[i], frames[i]['seats'][key][:2])]
    before = unseen[-1] if unseen else got - 1
    old_line = frames[got - 1]['line']
    stills = [draw(world, frames[i], *texts[n], before=old_line if n == 1 else None)
              for n, i in enumerate((before, min(got + 2, len(frames) - 1), beside))]
    sheet = Image.new('RGB', (SIZE * 3 + 24, SIZE + PANEL), (200, 200, 205))
    for n, still in enumerate(stills):
        sheet.paste(still, (n * (SIZE + 12), 0))
    sheet.save(OUT / 'mind-moments.png', optimize=True)

    start, end = max(0, first - 12), min(len(frames), beside + 8)
    with tempfile.TemporaryDirectory() as folder:
        for n, i in enumerate(range(start, end)):
            part = 0 if i < got else (1 if i < beside - 4 else 2)
            if i < first:
                words = ('0 · Driving', ['The signs ahead (dashed) are not in memory yet.', ''])
            else:
                words = texts[part]
            draw(world, frames[i], *words, before=old_line if got <= i < got + 12 else None).save(f'{folder}/{n:04d}.png')
        # one frame was kept every 0.1 s: playing 4 a second is 2.5 times slower than the round
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', '4', '-i', f'{folder}/%04d.png', '-vf',
                        'tpad=stop_mode=clone:stop_duration=2,split[a][b];[a]palettegen=max_colors=64[p];'
                        '[b][p]paletteuse=dither=none', str(OUT / 'mind-grey-to-colour.gif')], check=True)
    print('drew seat', key, colour, 'times', [round(frames[i]['t'], 1) for i in (before, got, beside)],
          'frames in the clip', end - start)


if __name__ == '__main__':
    main()
