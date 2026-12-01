[Main page](../../README.md#open-logic) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Open_Challenge-6d28d9?style=for-the-badge" height="52" alt="Open Challenge"></p>

# Open Challenge: technical guide

Here we explain in detail how Sami solves the Open Challenge, with the real code. If you want the short version first, read it on the [main page](../../README.md#open-logic).

All the decisions are in one ROS 2 package, [`robotek_open`](robotek_open), version **v5**.

**Run it on the car:**

```bash
bash tools/car-run.sh open
```

**Test it without a car:**

```bash
python3 -m pytest src/OPEN_CHALLENGE/robotek_open/test
```

**In this guide:** [the idea](#idea) · [the states](#states) · [step by step](#code-setup) · [when things go wrong](#edge-cases) · [how we tested](#testing) · [settings and files](#files)

---

<a id="idea"></a>

## 💡 The idea

Before each round the inner walls move, so the lanes can be wide or narrow, and the car may drive in either direction. So we only use what is **always true** on this track: the straights are straight, every corner is 90°, and the inner wall is a closed square.

That is why Sami needs **no map and does not need to know where it is**. The gyroscope tells it where it is pointing, the LiDAR how far the walls are, and the camera, only at the start, which way to drive. It does not read the motor's encoder.

![Three moments of a corner: not yet, turn, arc](../../other/media/open/corner-moments.png)

<p align="center"><img src="../../other/media/open/corner.gif" width="40%" alt="Animation of one corner"></p>

<sub>Drawn in our simulation lab with the same decision code. The car's position comes from the simulator only to draw it.</sub>

<a id="states"></a>

## The states

A **state** is what Sami is doing right now. At each moment it is in exactly one, and each has a clear rule to move on.

```mermaid
flowchart TD
  A([Start]) --> B["CALIBRATE<br/>stand still 0.3 s"]
  B --> C{"DETECT_DIRECTION<br/>which line looks longer?"}
  C -- "decided, or default after 1 s" --> D["FOLLOW<br/>go straight"]
  C -- "nothing for 15 s<br/>and no default" --> X([DIRECTION_FAULT])
  D --> E{"Three answers<br/>are yes?"}
  E -- no --> D
  E -- yes --> F["TURN<br/>90°"]
  F --> G{"12 corners?"}
  G -- no --> D
  G -- yes --> H["FINISH<br/>drive back to the start"]
  H --> I([DONE])
```

| State | What Sami does | Why it exists |
| --- | --- | --- |
| `CALIBRATE` | Stays still 0.3 s and measures the gyroscope error and the front distance | The gyroscope shows a small turn even when still, and the distance says later where to stop. The rules only allow this after Start |
| `DETECT_DIRECTION` | Looks at the blue and orange lines | Nobody tells the car which way to drive |
| `FOLLOW` | Drives straight until the three turning questions are all yes | It is most of the track |
| `TURN` | Turns the wheels fully to the new direction | The car cannot turn sharply, so the turn has its own rule |
| `FINISH` | Drives slowly back to where it started and straightens | The round must end stopped in the start section |
| `DONE` | Stands still | The round is over |

There are also `OPERATOR_STOP` (second button press), `CRASH` (an optional detector, off by default) and `DIRECTION_FAULT` (no direction after 15 s).

---

<a id="code-setup"></a>

## 1️⃣ Which way do we go?

Sami stands still, then looks at the floor: the line that **looks longer**, blue or orange, gives the direction. Several pictures in a row must agree. If the camera cannot decide in 1 s, the car's settings take counter-clockwise and let the LiDAR correct it.

> [!NOTE]
> **The LiDAR can overrule the camera.** Once, a reflection hid the blue line and the car went the wrong way. Now, before the first corner, if the side that should be the outer wall looks open in 3 scans, Sami swaps the direction.

<details>
<summary><b>💻 The camera's vote</b></summary>

`+1` means counter-clockwise.

```python
self.blue_length = self.line_length(blue)
self.orange_length = self.line_length(orange)
longest = max(self.blue_length, self.orange_length)
self.confidence = abs(self.blue_length - self.orange_length) / max(longest, 1.0)
candidate = 0
if longest >= self.min_length and self.confidence >= self.min_confidence:
    candidate = 1 if self.blue_length > self.orange_length else -1
self.hits = self.hits + 1 if candidate and candidate == self.candidate else 0
if candidate and candidate != self.candidate:
    self.hits = 1
self.candidate = candidate
self.direction = candidate if self.hits >= self.confirmations else 0
```
<sub><a href="robotek_open/robotek_open/open_vision.py#L139-L150">open_vision.py, lines 139–150</a></sub>

</details>

<details>
<summary><b>💻 The LiDAR's veto</b></summary>

```python
outer = scene.right if self.direction == 'ccw' else scene.left
wrong = math.isfinite(outer) and outer > WRONG_SIDE_OPEN and math.isfinite(inner) and inner < ISLAND_OPEN
self._wrong_side = self._wrong_side + 1 if wrong else 0
if self._wrong_side >= WRONG_SIDE_SCANS:
    self.direction = 'cw' if self.direction == 'ccw' else 'ccw'
    self.direction_flipped, self._wrong_side, self._hits = True, 0, 0
```
<sub><a href="robotek_open/robotek_open/v5/mission.py#L215-L220">mission.py, lines 215–220</a></sub>

</details>

## 📡 What the LiDAR tells the code

The decisions never read the raw scan. [`scene.py`](robotek_open/robotek_open/v5/scene.py) turns each scan into a few values:

| Value | What it means |
| --- | --- |
| `left`, `right` | How far the wall is on each side |
| `front_axis` | How far the wall ahead is, measured **along the track**, not along the car |
| `island_end` | Where the visible inner wall ends |
| `wall_heading` | How much the car is turned compared with the inner wall |

<details>
<summary><b>💻 One scan becomes these numbers</b></summary>

```python
def scene_from_scan(scan, forward_yaw=0.0, direction='ccw'):
    """One LaserScan (ranges, angle_min, angle_increment, range_min, range_max) -> Scene."""
    angles, ranges, ok = scan_arrays(scan)
    sign = 1.0 if direction == 'ccw' else -1.0
    wall = island_wall(angles, ranges, ok, sign)
    return Scene(
        left=_median_range(angles, ranges, ok, math.pi / 2),
        right=_median_range(angles, ranges, ok, -math.pi / 2),
        front_axis=_front_axis(angles, ranges, ok, forward_yaw),
        island_end=wall.end,
        # The island wall's line gives the heading too (a separate fit of both side walls gave the same rounds with
        # the gyro reading 6 % short;).
        wall_heading=-sign * math.atan(wall.slope) if math.isfinite(wall.offset) else math.inf)
```
<sub><a href="robotek_open/robotek_open/v5/scene.py#L28-L40">scene.py, lines 28–40</a></sub>

</details>

<a id="code-follow"></a>

## 2️⃣ Going straight

Sami has a **goal direction**. One part of the formula steers toward it and another one stops it from swinging:

```math
\delta = 0.8\,(\theta_{goal} + b - \theta) - 0.1\,r
```

In words: $\theta_{goal} - \theta$ is how far it points from the goal; $b$ is a small extra turn to stay **0.50 m** from the inner wall; and $r$ is how fast it is turning right now.

**Why we do it this way.** These are results from our simulation lab:

| What we compared | Without it | With our method |
| --- | --- | --- |
| Correcting the gyroscope with the inner wall (gyroscope reading 6 % short) | 0 of 320 rounds | 320 of 320 rounds |
| Measuring distance with the front wall, instead of "speed × time" | 730 of 864 | 2590 of 2592 |
| Slowing before corners, when the LiDAR skips data | 39 % without contact | about 79 % |

We also removed an extra term and a filter from an earlier version, because they did not help.

<details>
<summary><b>💻 Steering and speed on a straight</b></summary>

```python
bias = self._lateral(scene, inner, island_open, sign)
steer = clamp(KP * wrap(self.goal + bias - self.yaw) - DAMPING * gyro, -STEER, STEER)
return self._straight_speed(), steer
```
<sub><a href="robotek_open/robotek_open/v5/mission.py#L201-L203">mission.py, lines 201–203</a></sub>

```python
gap = self.front - self.p.turn_front_distance - self.p.brake_margin
return min(self.p.cruise_speed, self.p.corner_speed + BRAKE_GAIN * max(0.0, gap))
```
<sub><a href="robotek_open/robotek_open/v5/mission.py#L280-L281">mission.py, lines 280–281</a></sub>

</details>

<a id="code-turn"></a>

## 3️⃣ When to turn

Sami turns only when **all three** answers are yes:

1. **Have I driven 0.25 m since the last corner?** So it does not see the same corner again.
2. **Is the front wall 1.19 m away or closer?** The corner is near.
3. **Has the inner wall ended?** The side looks open, or the end of the wall was seen ahead in 2 scans in a row.

Each question protects against a different mistake. For the third one we compared options: using only "the side is open" gave **45 %** of rounds without contact when the LiDAR skipped data (and was 3 s slower); only "looking ahead" gave **5 %**. Asking for 1 scan instead of 2 was better with missing data (80 %) but worse with good data (**94 %** against 100 %).

Then the goal changes by 90°, the wheels turn fully, and Sami lets go about **17° before** the goal; the straight rule finishes the turn.

<details>
<summary><b>💻 The three questions</b></summary>

```python
def turn_checks(self, scene, island_open):
    """The three conditions of a turn, (ARM_DISTANCE driven since the last corner, front wall near, island
    ended); also shown in RViz."""
    return (not self.arc and self.travelled >= ARM_DISTANCE,
            self.front <= self.p.turn_front_distance,
            island_open or self._hits >= CONFIRMATIONS)
```
<sub><a href="robotek_open/robotek_open/v5/mission.py#L256-L261">mission.py, lines 256–261</a></sub>

</details>

<details>
<summary><b>💻 How "the inner wall has ended" is confirmed</b></summary>

The end of the wall must be seen ahead in 2 scans in a row, so that one odd scan cannot start a turn:

```python
if scene is not self._scene:
    self._scene = scene
    self._hits = self._hits + 1 if 0.0 <= scene.island_end <= self.lookahead(inner) else 0
```
<sub><a href="robotek_open/robotek_open/v5/mission.py#L248-L250">mission.py, lines 248–250</a></sub>

</details>

<details>
<summary><b>💻 The arc</b></summary>

```python
if abs(wrap(self.goal - self.yaw)) <= self.p.turn_tolerance:
    self.arc, self.travelled, self._front_ref = False, 0.0, None
    self._gap = self.p.inner_gap                             # the next corridor's width is not known yet
    self.completed += 1
return sign * STEER
```
<sub><a href="robotek_open/robotek_open/v5/mission.py#L286-L290">mission.py, lines 286–290</a></sub>

</details>

<a id="code-finish"></a>

## 4️⃣ Finishing

After **12 corners** Sami drives slowly until the front wall is about as far as at the start. It waits until it points straight (braking with the wheels turned made it roll into the inner wall), brakes completely, stays still for 0.9 s and reports `DONE`.

**Why it brakes at once:** when it slowed down gently, only about 20 % of rounds counted as stopped for the judge; braking completely, **2576 of 2592** good rounds did.

<details>
<summary><b>💻 The finish</b></summary>

```python
def _finish(self, dt, scene, gyro):
    """Back in the start section: drive slowly until the front range matches the one seen at Start."""
    p = self.p
    steer = clamp(KP * wrap(self.goal - self.yaw) - DAMPING * gyro, -STEER, STEER)
    if not self._braking:
        if not math.isfinite(scene.front_axis):
            return 0.0, steer
        # Not while the car is still turned: a 0 speed keeps the wheels where they are (the Twist has no steering
        # without speed), and a start 0.3 m behind the section's centre braked at full lock right after the last
        # corner and rolled into the island. Judged by the heading: the
        # commanded steering is already small while the car still turns (212 of 2592 rounds).
        turned = abs(wrap(self.goal - self.yaw)) > FINISH_STRAIGHT
        if turned or (math.isfinite(self._start_front) and scene.front_axis > self._start_front + p.finish_lead):
            return p.finish_speed, steer
        self._braking = True                           # latched: range noise must not restart the motor
    self._rest += dt
    if self._rest >= FINISH_STOP_WAIT:
        self._stop('done')
```
<sub><a href="robotek_open/robotek_open/v5/mission.py#L292-L309">mission.py, lines 292–309</a></sub>

</details>

---

<a id="edge-cases"></a>

## When things go wrong

| What can go wrong | What Sami does |
| --- | --- |
| The camera picks the wrong direction | Before the first corner, the LiDAR can change it |
| The camera cannot decide | It takes a default direction and the LiDAR checks it |
| A narrow lane | It stays closer to the inner wall, to keep 25 cm from the outer one |
| The LiDAR skips data | It estimates the front distance from the speed; if the data is older than 1 s, it stops |
| Part of a wall gives no reading | Only rays that do return count as "seeing past the wall", so a hole is not read as its end |
| Braking with the wheels turned | It waits until it is almost straight |
| Someone presses the button again | It stops |

---

<a id="testing"></a>

## 🔬 How we tested it

We try each change in our **simulation lab** on the 16 inner-wall layouts of the rules, in both directions, with sensor noise. We keep a change only if it is better. We also run "stress" tests where the simulated LiDAR skips data the way our real one does. We look first at rounds finished without touching anything, then at time.

The percentages above come from different test runs on a development copy of this code ([how they were measured](../../other/evidence/README.md#open)), so compare numbers only inside the same sentence.

**On the real car:** three laps in **30.9 s** from Start to stop, which our coach called perfect. There was no judge and the car still had its previous gears. We have no log file of that round ([what we do have](../../other/evidence/README.md#car)).

> [!NOTE]
> We simplified this code after that round. A new full round with this final version is on our test plan.

<a id="files"></a>

## 🎛️ Settings and files

The car's values are in [`config/car_picam.yaml`](robotek_open/config/car_picam.yaml), which is loaded automatically. These are the main ones:

| Setting | Value | What it changes |
| --- | --- | --- |
| `cruise_speed` | 0.85 m/s | Speed on the straights |
| `corner_speed` | 0.64 m/s | Speed in the corners |
| `brake_margin` | 0.35 m | How early it slows before a corner |
| `inner_gap` | 0.50 m | Distance kept from the inner wall |
| `turn_tolerance` | 0.30 rad | Where the turn ends |
| `finish_speed` | 0.32 m/s | Speed of the last part |

The other values in the code are faster ones for simulation. All of them are in [`mission.py`](robotek_open/robotek_open/v5/mission.py) and [`settings.py`](robotek_open/robotek_open/v5/settings.py).

**What each file does:**

| File | What it does |
| --- | --- |
| [`v5/mission.py`](robotek_open/robotek_open/v5/mission.py) | All the decisions, without ROS. Main functions: `_setup`, `_choose_direction`, `_check_direction`, `_correct_heading`, `turn_checks`, `_lateral`, `_straight_speed`, `_arc_steer`, `_finish` |
| [`v5/scene.py`](robotek_open/robotek_open/v5/scene.py) | Turns a LiDAR scan into the values above |
| [`open_vision.py`](robotek_open/robotek_open/open_vision.py) | Finds the blue and orange lines |
| [`v5/node.py`](robotek_open/robotek_open/v5/node.py) | The ROS node: sensor data in, speed and turn out |
| [`v5/settings.py`](robotek_open/robotek_open/v5/settings.py), [`v5/crash_watch.py`](robotek_open/robotek_open/v5/crash_watch.py) | Settings and the optional crash detector |
| [`v5/recording.py`](robotek_open/robotek_open/v5/recording.py), [`open_recording.py`](robotek_open/robotek_open/open_recording.py) | Save what happened in a round |
| [`open_constants.py`](robotek_open/robotek_open/open_constants.py), [`open_mission_clock.py`](robotek_open/robotek_open/open_mission_clock.py) | Fixed values and the clock of the final stop |
| [`test/`](robotek_open/test) | Tests that run without ROS |
