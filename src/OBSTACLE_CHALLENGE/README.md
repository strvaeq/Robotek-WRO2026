[Main page](../../README.md#obstacle-logic) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Obstacle_Challenge-6d28d9?style=for-the-badge" height="52" alt="Obstacle Challenge"></p>

# Obstacle Challenge: technical guide

Here we explain in detail how Sami solves the Obstacle Challenge, with the real code. If you want the short version first, with more pictures, read it on the [main page](../../README.md#obstacle-logic).

All the decisions are in one ROS 2 package, [`robotek_obstacle_v3`](robotek_obstacle_v3), in its final version.

**Run it on the car** (it starts in the parking space, drives three laps and parks):

```bash
bash tools/obstacle-round.sh
```

It uses [`car_picam_park_round.yaml`](robotek_obstacle_v3/config/car_picam_park_round.yaml).

**Test it without a car:**

```bash
python3 -m pytest src/OBSTACLE_CHALLENGE/robotek_obstacle_v3/test
```

**In this guide:** [the idea](#idea) · [the states](#states) · [step by step](#code-setup) · [when things go wrong](#code-safety) · [parking](#code-park) · [how we tested](#testing) · [files](#files)

---

<a id="idea"></a>

## 💡 The idea

The LiDAR knows **where** a sign is but not its colour. The 📷 camera knows **the colour** but not the distance, and only looks forward. So Sami combines them, **remembers** each sign and **plans** its path around them. Red is passed on its right and green on its left.

![Unknown sign, red sign with a new path, passing](../../other/media/obstacle/mind-moments.png)

<sub>Drawn in our simulation lab from the memory of the same decision code. Yellow: camera area. Blue: LiDAR. Purple: planned path. Dashed squares: where signs really are, which Sami does not know.</sub>

```mermaid
flowchart LR
  A["LiDAR finds<br/>something small"] --> B["Remember it<br/>in a seat: ?"] --> C["Camera gives<br/>a colour"] --> D["Move the<br/>planned path"] --> E["Steer to<br/>the path"]
```

<a id="states"></a>

## The states

A **state** is what Sami is doing right now.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> SETUP: Start button
  SETUP --> LOT_EXIT: in the parking space
  SETUP --> RUN: in the lane
  LOT_EXIT --> RUN
  RUN --> PARK: 3 laps
  PARK --> STOP
  RUN --> WAIT_SENSOR: old data
  WAIT_SENSOR --> RUN
  RUN --> FAULT: 180 s
```

| State | What Sami does | Why it exists |
| --- | --- | --- |
| `SETUP` | Measures the gyroscope error and finds the direction | Everything after depends on both |
| `LOT_EXIT` | Leaves the parking space with timed forward and back moves | One turn is impossible there, and the walls are too close to know the position well |
| `RUN` | Drives the three laps: position, memory, plan, steering and speed | It is the main part of the round |
| `PARK` | Parks | It is a different job: slow, in reverse and by centimetres |
| `STOP` (shown as `DONE`) | Stands still | The round is over |
| `WAIT_SENSOR` | Stays still while sensor data is old | It must not drive blind |
| `FAULT` | Stops after 180 s | The time limit of the rules |

The decisions are written **only for counter-clockwise**. In a clockwise round, Sami mirrors what it sees (and swaps red and green) before deciding, and mirrors the steering back. *Why:* one set of rules to test instead of two.

---

<a id="code-setup"></a>

## 1️⃣ Which way do I go?

Sami stands still for **0.3 s** to measure the gyroscope's error. Then:

* **In the lane:** it fits the LiDAR scan to the walls once as clockwise and once as counter-clockwise. The better one must win by a margin (0.10 at first, 0.03 after 1 s, so it always decides).
* **In the parking space:** the car is about 1 cm from the outer wall. A wall close on the right means counter-clockwise. The LiDAR cannot see very close things, so a side with no readings counts as the close one.

<details>
<summary><b>💻 Bias, then direction</b></summary>

```python
if self._calib[0] < CALIBRATE_SECONDS:
    self._calib[0] += dt
    self._calib[1] += gyro
    self._calib[2] += 1
    if self._calib[0] >= CALIBRATE_SECONDS:
        self.gyro_bias = self._calib[1] / max(self._calib[2], 1)
        self.yaw_zero = yaw
    return 0.0, 0.0, 'SETUP'
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/mission.py#L183-L190">mission.py, lines 183–190</a></sub>

```python
needed = DIRECTION_MARGIN[0] if self._direction_wait < DIRECTION_WAIT else DIRECTION_MARGIN[1]
if margin >= needed and sign:
    self.selected_direction = 'ccw' if sign > 0 else 'cw'
    self.loc.initialize(*scan_points(scan, sign), 0.0)
    self.loc_th0 = self.loc.th
    x, y, _ = self.loc.x, self.loc.y, self.loc.th
    self.pose = (x, y, self.loc.th)
    self.phi = float(track_s(x, y))
    self.state = 'RUN'
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/mission.py#L197-L205">mission.py, lines 197–205</a></sub>

</details>

<a id="code-lot"></a>

## 2️⃣ Leaving the parking space

There are only a few centimetres free around the car, so it goes **forward and back several times** turning fully. These are the moves of our tested command:

```text
L+0.25   R−0.3   L+0.25   R−0.3   L+0.25   R−0.3   C−0.2
```

`L` turns away from the wall, `R` toward it, `C` is straight; `+` is forward, `−` is back, and the number is seconds. Before each move it waits **0.5 s** for the steering, and after it **0.4 s** to be still. When reversing, the rear sensor can end a move early (under 20 mm).

![How much the car turned after each move](../../other/media/chart-lot-exit.svg)

<sub>Real car: it turned 77° after seven moves, 8.2 s after Start.</sub>

<details>
<summary><b>💻 Pauses and rear sensor (the defaults here are replaced by the command above)</b></summary>

```python
DEFAULT_STEPS = 'L+0.45 R-0.55 L+0.45 R-0.55 L+0.45 R-0.55 L+0.78 C-0.4'
REAR_STOP_MM = 20             # mm of the rear sensor that end the backing move
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/lot_exit.py#L22-L23">lot_exit.py, lines 22–23</a></sub>

```python
SETTLE_S = 0.4
PRESTEER_S = 0.5             # s with the car stopped and the wheels turning to full lock before each move
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/lot_exit.py#L28-L29">lot_exit.py, lines 28–29</a></sub>

</details>

<a id="code-signs"></a>

## 3️⃣ Finding signs and their colour

* **📡 LiDAR** ([`perception.py`](robotek_obstacle_v3/robotek_obstacle_v3/perception.py)): where two neighbouring points are more than 7 cm apart, one object ends. A group 1.5 to 12 cm wide can be a sign; walls are much longer. The LiDAR only touches the front face, so the point is moved 2.5 cm back, to the middle of the sign.
* **📷 Camera** ([`obstacle_vision.py`](../robotek_course/robotek_course/obstacle_vision.py)): it keeps red and green shapes that are big enough (at least 30 pixels, 8 high) and **taller than wide**. A line on the floor is flat; a sign stands up.
* **🤝 Both must agree:** the shape and the group must be in the same direction and place. If red and green claim the same group, Sami believes **neither**. *Why:* a wrong colour can lose the round; "unknown" does not.

<p align="center">
  <img src="../../other/media/obstacle/sim-camera-green.jpg" width="32%" alt="Green detected in the simulator">
  <img src="../../other/media/obstacle/sim-camera-red.jpg" width="32%" alt="Red detected in the simulator">
  <img src="../../v-photos/version-12/rviz-detector-pillars.jpg" width="30%" alt="Detector with the real camera">
</p>

<details>
<summary><b>💻 Groups, shape test and pairing</b></summary>

```python
point = (distance * math.cos(angle), distance * math.sin(angle))
if group and math.dist(point, group[-1]) > .07:
    groups.append(group)
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/perception.py#L19-L21">perception.py, lines 19–21</a></sub>

```python
if not .015 <= diameter <= .12:
    continue
x, y = pts.mean(axis=0)
distance = math.hypot(x, y)
# Correct the observed front surface toward the 5 cm pillar center.
x += .025 * x / distance
y += .025 * y / distance
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/perception.py#L32-L38">perception.py, lines 32–38</a></sub>

```python
if cv2.contourArea(contour) < min_area or h < 8 or h < 1.05 * w:
    continue          # signs are taller than wide; floor patches are not
u = (x + w / 2 - width / 2) / focal
v = (y + h / 2 - height / 2) / focal
bearing = math.atan2(-u, math.cos(pitch) - v * math.sin(pitch)) + yaw
blocks.append(dict(color=color, bearing=bearing, box=(x, y, w, h)))
```
<sub><a href="../robotek_course/robotek_course/obstacle_vision.py#L81-L86">obstacle_vision.py, lines 81–86</a></sub>

```python
for index, matches in proposals.items():
    if len({b['color'] for b, _ in matches}) != 1:
        continue
    block, error = min(matches, key=lambda pair: pair[1])
    result.append(dict(clusters[index], color=block['color'], angular_error=error, box=block['box']))
```
<sub><a href="../robotek_course/robotek_course/obstacle_vision.py#L102-L106">obstacle_vision.py, lines 102–106</a></sub>

</details>

The camera's colour ranges and angles are in the car's settings file, measured against the LiDAR: `camera_hfov` 1.78 rad (about 102°), `camera_pitch` 0.14, `camera_yaw` 0.054, `red_hsv` `170,6,90,80`, `green_hsv` `40,85,70,60`. We use **HSV** colours because the colour itself (hue) separates red from green better than the brightness.

<a id="code-memory"></a>

## 4️⃣ Remembering the signs

The rules only allow signs in fixed places, the **seats**: the start, middle or end of a straight, 10 cm to each side of the middle of the lane.

1. Each LiDAR group goes to the **nearest seat**, so noisy points become a few fixed places.
2. After **2** sightings the seat holds a sign, still **?**. One stray point cannot create a sign.
3. Each picture gives one **vote** for a colour. One bad picture cannot change it.
4. The seat is kept for the **whole round**: a colour seen on lap 1 is known on lap 3.

![When each sign was found, coloured and passed](../../other/media/chart-sign-memory.svg)

<sub>Real car: for one sign, the colour arrived 5.2 s after the LiDAR found it.</sub>

<details>
<summary><b>💻 Seats and votes</b></summary>

```python
for cluster in self._clusters:
    position = self._pillar_position(cluster, x, y, th, sign)
    if position is None or abs(position[1]) > SECTOR:
        continue
    seat = round(position[0] * 2.0) / 2.0
    if abs(position[0] - seat) > SEAT_SNAP or seat % 2.0 > 1.0:
        continue
    entry = self._seats.setdefault(int(round(seat * 2.0)) % 16, [0.0, {}, 0])
    entry[0] = 0.1 if position[1] >= 0.0 else -0.1
    entry[2] += 1
    colour = self._colour(cluster, sign)
    if colour is not None:
        entry[1][colour] = entry[1].get(colour, 0) + 1
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/mission.py#L583-L595">mission.py, lines 583–595</a></sub>

`entry` holds the side of the lane (±0.1 m), the colour votes and the number of sightings.

</details>

<a id="code-line"></a>

## 5️⃣ Planning the path

Sami draws its path **before** reaching each sign. With positive numbers toward the inner wall:

```math
y_{car} = \mathrm{clamp}\big(y_{sign} \pm (0.18 + 0.074),\ \pm 0.36\big)\ \text{m}
\qquad (+\ \text{green},\ -\ \text{red})
```

In words: the middle of the car passes 18 cm of safety plus half its width (7.4 cm) from the sign, without leaving the lane. With an unknown colour it keeps to the middle.

<details>
<summary><b>💻 The whole side rule</b></summary>

```python
def _side_offset(self, lateral, colour):
    """Lateral offset that passes a sign on its side; away from it while the colour is unknown."""
    if colour is None:
        # Sign rows are 0.1 m off the centre and the car is 0.148 m wide.
        return -self.p.unknown_offset if lateral >= 0.0 else self.p.unknown_offset
    if self.p.lane_offset > 0.0:
        # Two lanes, as if the sign took both rows of its side.
        return -self.p.lane_offset if colour == 'red' else self.p.lane_offset
    clearance = self.p.pillar_clearance + OUTLINE_HALF_WIDTH
    offset = lateral - clearance if colour == 'red' else lateral + clearance
    return scene.clamp(offset, -0.36, 0.36)
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/mission.py#L639-L649">mission.py, lines 639–649</a></sub>

</details>

Each offset is held a little before and after its sign, with straight ramps between them, and a new colour redraws the path.

<details>
<summary><b>💻 Building the line</b></summary>

```python
knots = [(s + d, sign[2]) for s, sign in signs.items() for d in (-HOLD, HOLD)]
knots += self._lookouts(signs)
first = 2 * math.floor((self.phi - 1.3 - 1.0) / 2.0) + 1
for start in range(first, int(self.phi + HORIZON) + 1, 2):
    line = self._corner(start, signs)
    if line:
        knots = [k for k in knots if not line[0][0] <= k[0] <= line[-1][0]] + line
return sorted(knots)
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/mission.py#L664-L671">mission.py, lines 664–671</a></sub>

</details>

**Corners** ([`corner.py`](robotek_obstacle_v3/robotek_obstacle_v3/corner.py)). Sami tries paths made of straight, curve and straight. Each one is **driven by a simulated car** with the same slow steering, and the one that stays farthest from walls and signs wins. *Why:* the path we draw is not exactly what a slow servo drives; in our lab this gave 149 correct rounds of 200 instead of 145. Most results are calculated in advance ([`corner_table.py`](robotek_obstacle_v3/robotek_obstacle_v3/corner_table.py)) to save time on the Pi.

In one real round: **19 of 19 signs passed on the correct side** (positions estimated by the car, without a judge).

<a id="code-steering"></a>

## 6️⃣ Following the path

First Sami needs to know **where it is** ([`localizer.py`](robotek_obstacle_v3/robotek_obstacle_v3/localizer.py)). There is no encoder reading, so it estimates the distance by comparing LiDAR scans, uses the gyroscope for the direction, and corrects both by fitting the points to the known walls. Then, 50 times a second:

```math
\delta = \underbrace{\arctan(L\,\kappa)}_{\text{the path bends}} - \underbrace{6\,e_y}_{\text{beside the path}} - \underbrace{1.5\,e_\psi}_{\text{pointing wrong}} - \underbrace{0.2\,r}_{\text{do not swing}}
```

It reads the bend 10 cm ahead, to make up for the delay of the servo and motor. *Why not just aim at a point ahead* (a method called pure pursuit)? It cut corners about 6 cm toward the inner wall.

<details>
<summary><b>💻 The steering</b></summary>

```python
px, py, heading, _ = self._reference(self.phi)
preview = max(PREVIEW, abs(self.speed) * self.p.preview_time)
kappa = self._reference(scene.advance(self.phi, preview))[3]
error = -(x - px) * math.sin(heading) + (y - py) * math.cos(heading)
steer = (math.atan(WHEELBASE * kappa) - LATERAL_GAIN * error
         - self.p.steer_kp * wrap(th - heading) - self.p.steer_kd * gyro)
return scene.clamp(steer, -self.p.steer_limit, self.p.steer_limit)
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/mission.py#L432-L438">mission.py, lines 432–438</a></sub>

</details>

**When a colour is still unknown** near a corner, Sami moves a little toward the inner wall to see around it sooner (*lookout*), and once per sign it can reverse until it points 15° toward it and wait for a picture (*peek*). With a sign too close at the start, it stays still to see it, or backs up at most 0.5 m.

<a id="code-safety"></a>

## When things go wrong

| What happens | What Sami does | Why |
| --- | --- | --- |
| Something is right ahead and turning would still hit it | Brakes, reverses turning fully and tries again, longer each time | So it does not get stuck repeating the same move |
| It asks to turn fully but hardly turns ([`steer_watch.py`](robotek_obstacle_v3/robotek_obstacle_v3/steer_watch.py)) | Stops and centres the wheels | It happened in two crashes. In the lab with simulated steering faults, correct rounds went from 86 to 99 and from 110 to 132 |
| Sensor data is old | Waits (`WAIT_SENSOR`): LiDAR and gyroscope older than 0.35 s, camera older than 0.8 s | It must not drive blind |
| The camera stops | After 1.5 s it continues with the remembered colours | It once stopped during a round |
| Raw pictures do not arrive on a busy Pi | The car uses compressed JPEG pictures | Almost no raw pictures arrived; the JPEG ones did |
| 180 s pass | Stops (`FAULT`) | The time limit |

<details>
<summary><b>💻 "Is my data fresh?"</b></summary>

```python
stamps = {'scan': self.scan_stamp, 'imu': self._imu_stamp}
# Lost = it worked and stopped; a camera that never sent a frame still holds the round at Start.
self.camera_lost = self.started and self.signs_stamp > -math.inf and now - self.signs_stamp > CAMERA_LOST
if self.mission.state != 'PARK' and not self.camera_lost:
    stamps['camera'] = self.signs_stamp
return {name: now - t for name, t in stamps.items()
        if not 0 <= now - t < (CAMERA_MAX_AGE if name == 'camera' else SENSOR_MAX_AGE)}
```
<sub><a href="robotek_obstacle_v3/robotek_obstacle_v3/strategy.py#L45-L51">strategy.py, lines 45–51</a></sub>

</details>

<a id="code-park"></a>

## 7️⃣ Parking

The code has two ways. The first one (`park_mode: 0`, [`park.py`](robotek_obstacle_v3/robotek_obstacle_v3/park.py) and [`parking_search.py`](robotek_obstacle_v3/robotek_obstacle_v3/parking_search.py)) **plans** about 14 short moves. It failed on the real car because the motor cannot go that slowly. The car uses the second one (`park_mode: 1`, [`park_fixed.py`](robotek_obstacle_v3/robotek_obstacle_v3/park_fixed.py)), where **each step ends on a sensor**. In a lab test of parking only: **195 of 200** with the second way, **35 of 200** with the first.

```mermaid
flowchart LR
  A["Drive past<br/>the space"] --> B["Reverse<br/>turning"] --> C["Reverse straight<br/>into the space"] --> D["Final small<br/>moves"]
```

The final moves are `C+0.20 R-0.40 L-0.50 R+0.05 L-0.15 R+0.1 L-0.1`. They are timed (seconds, written like the moves that leave the space): with the tested settings (`park_fixed_partial: 1`) only the steps before them end on a sensor.

**On the real car:**

| Test | Result |
| --- | --- |
| Full round: leave the space, three laps, park | Ended **partly parked** (106 s). It did not have the final small moves yet |
| Parking only, counter-clockwise, with the final moves | Ended **parallel** in the space, judged by our coach |
| Parking clockwise | **Does not work yet** |

> [!IMPORTANT]
> `tools/obstacle-round.sh` joins the full round with the final moves. A complete round with that combination is still on our test plan.

<a id="testing"></a>

## 🔬 How we tested and tuned

We added each idea as a setting that starts **off**, tried it alone in our simulation lab, and kept it only if it was better on **two different sets of tracks**. Then Gazebo, then the car. We count correct rounds first, then rounds without contact, signs passed correctly and time.

**What we tried** in the lab, with 200 rounds with parking:

| Idea | Correct rounds | Decision |
| --- | --- | --- |
| Starting point | 145 of 200 | — |
| Simulated corners, slower in tight ones and a shorter front limit | **156** of 200 (155 on new tracks) | ✅ Adopted |
| Faster once all signs are known (without parking) | 261, 252 and 240 of 300, against 265 | ❌ Broke rounds and saved little time |
| Two fixed lanes for all signs (without parking) | 239 and 224 of 300, against 265 | ❌ |
| A guard that reacts to the map | 126 of 200 | ❌ Backing up inside a corner is worse |

([How they were measured](../../other/evidence/README.md#obstacle))

**Latest results:**

| Where | Result |
| --- | --- |
| Lab, with the code of this repository, without parking | **100 of 100** correct (110 s on average) |
| Lab, with parking (it parks in a different way from the car) | **88 of 100** correct |
| Real car | 19 of 19 signs on the correct side, partly parked, without an official judge |

Automatic tests run on GitHub after every change.

**Still to test:** a full round on the car with the final parking moves, and clockwise parking.

<a id="files"></a>

## 📁 Files

All are in [`robotek_obstacle_v3/robotek_obstacle_v3`](robotek_obstacle_v3/robotek_obstacle_v3).

| Files | What they do |
| --- | --- |
| [`drive.py`](robotek_obstacle_v3/robotek_obstacle_v3/drive.py), [`strategy.py`](robotek_obstacle_v3/robotek_obstacle_v3/strategy.py) | The ROS node and its link with the decisions; old data and the 180 s limit |
| [`mission.py`](robotek_obstacle_v3/robotek_obstacle_v3/mission.py) | All the decisions. Memory: `_remember`, `_colour`, `_next_pillar`. Path: `_side_offset`, `_plan`, `_lookouts`, `_corner`. Driving: `_steer`, `_reference`, `_speed`. Special cases: `_start`, `_look`, `_recover`, `_front_recovery` |
| [`perception.py`](robotek_obstacle_v3/robotek_obstacle_v3/perception.py) | Finds the signs in the LiDAR |
| [`localizer.py`](robotek_obstacle_v3/robotek_obstacle_v3/localizer.py), [`field.py`](robotek_obstacle_v3/robotek_obstacle_v3/field.py), [`scene.py`](robotek_obstacle_v3/robotek_obstacle_v3/scene.py), [`car.py`](robotek_obstacle_v3/robotek_obstacle_v3/car.py) | Position, field, lane and car shape |
| [`lot_exit.py`](robotek_obstacle_v3/robotek_obstacle_v3/lot_exit.py), [`park.py`](robotek_obstacle_v3/robotek_obstacle_v3/park.py), [`parking_search.py`](robotek_obstacle_v3/robotek_obstacle_v3/parking_search.py), [`park_fixed.py`](robotek_obstacle_v3/robotek_obstacle_v3/park_fixed.py) | Leaving and entering the parking space |
| [`corner.py`](robotek_obstacle_v3/robotek_obstacle_v3/corner.py), [`corner_table.py`](robotek_obstacle_v3/robotek_obstacle_v3/corner_table.py) | Paths in the corners |
| [`steer_watch.py`](robotek_obstacle_v3/robotek_obstacle_v3/steer_watch.py), [`settings.py`](robotek_obstacle_v3/robotek_obstacle_v3/settings.py), [`recording.py`](robotek_obstacle_v3/robotek_obstacle_v3/recording.py) | Steering safety, settings and round records |
| [`config/`](robotek_obstacle_v3/config) · [`test/`](robotek_obstacle_v3/test) | Car settings and tests |

> [!NOTE]
> We kept the code exactly as it was on the car, so a few comments are old (the first lines of `mission.py` still say "no parking"). The behaviour is the one described here.
