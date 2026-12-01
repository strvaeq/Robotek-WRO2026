[ Main page](../../README.md#results) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Evaluation_and_simulation-6d28d9?style=for-the-badge" height="52" alt="Evaluation and simulation"></p>

#  robotek_evaluation: how we use simulation

**Everything here is only for simulation.** The real car uses none of it, and **no strategy may depend on it**.

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`robotek_evaluation/`](robotek_evaluation/) | **Tools to test strategies; they never run inside the car's strategy.**<br>• [`open_lab.py`](robotek_evaluation/open_lab.py): Runs a whole Open round in a few seconds.<br>• [`obstacle_lab.py`](robotek_evaluation/obstacle_lab.py): The same for the Obstacle.<br>• [`rule_judge.py`](robotek_evaluation/rule_judge.py): The referee of a recorded Open round.<br>• [`obstacle_judge.py`](robotek_evaluation/obstacle_judge.py): The referee of an Obstacle round.<br>• [`obstacle_field.py`](robotek_evaluation/obstacle_field.py): Builds Obstacle fields by the rules.<br>• [`obstacle_geometry.py`](robotek_evaluation/obstacle_geometry.py): Shapes and distances the referee uses.<br>• [`open_field_geometry.py`](robotek_evaluation/open_field_geometry.py): Reads the walls of an Open field.<br>• [`footprint.py`](robotek_evaluation/footprint.py): Where the body and wheels are on the floor.<br>• [`sim_actuator_model.py`](robotek_evaluation/sim_actuator_model.py): Makes the simulated servo and motor delay like the real ones.<br>• [`sim_math.py`](robotek_evaluation/sim_math.py): The maths of that model.<br>• [`sim_scan_model.py`](robotek_evaluation/sim_scan_model.py): Makes the simulated LiDAR lose rays like the real one.<br>• [`contact_log.py`](robotek_evaluation/contact_log.py): Writes one line per touch of a wall.<br>• [`contact_recorder.py`](robotek_evaluation/contact_recorder.py): Records touches in Gazebo.<br>• [`obstacle_recorder.py`](robotek_evaluation/obstacle_recorder.py): Records touches and moved signs. |
| 📁 [`config/`](config/) | **Measured behaviour of the real servo and motor.**<br>• [`real_car_v1.yaml`](config/real_car_v1.yaml): Values the simulator copies. |
| 📁 [`tools/`](tools/) | **Helper scripts.**<br>• [`clean_sim.sh`](tools/clean_sim.sh): Closes simulator programs left running.<br>• [`make_open_field.py`](tools/make_open_field.py): Creates an Open field from four lane widths. |
| 📁 [`test/`](test/) | **Automatic tests.** |
| 📁 `resource/` | One empty file with the package name. ROS 2 needs it to find the package, so do not delete it. |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`setup.py`](setup.py) | How Python installs the package: which files are copied and which commands (nodes) it creates. |
| 📄 [`setup.cfg`](setup.cfg) | A small setting that tells ROS 2 where to put those commands, so `ros2 run` can find them. |
| 📄 `__init__.py` (inside the code folders) | An empty or small file that tells Python the folder holds code. |

---

## ❓ Why we simulate

Setting up one round on the real field takes minutes; in our lab a round takes **seconds**. We can try hundreds of fields, starting places and sensor errors before touching the car. We keep a change only if it is better **over many rounds**.

> [!IMPORTANT]
> **A fair simulation:** the strategy only gets what the real car has (LiDAR, gyroscope and camera, with errors). At first we used Gazebo's exact position, which does not exist on the car. The true position is saved only to judge.

## Three steps

```mermaid
flowchart LR
  A["1 · Our lab<br/>seconds per round"] --> B["2 · Gazebo<br/>3D physics"] --> C["3 · The real car<br/>has the last word"]
```

1. **The lab** (plain Python) filters ideas quickly. It does not show wheel slip, real camera pictures, signs hiding each other or signs being moved.
2. **Gazebo** runs the same ROS programs as the car, with its measured servo, motor and sensors. It is still a model.
3. **The car** is the truth, but it is slow.

> Failing in the lab is bad news; passing proves nothing until the car agrees.

<p align="center">
  <img src="../../other/media/obstacle/mind-moments.png" width="56%" alt="View of the lab">
  <img src="../../v-photos/version-12/simulation.jpg" width="40%" alt="Gazebo">
</p>

##  What is in this folder

| File or part | Details |
| --- | --- |
| [`obstacle_lab.py`](robotek_evaluation/obstacle_lab.py) | A whole Obstacle round with parking, with simulated sensor errors and the car's delays. |
| [`obstacle_judge.py`](robotek_evaluation/obstacle_judge.py) and [`rule_judge.py`](robotek_evaluation/rule_judge.py) | Judge Obstacle and Open rounds. |
| [`obstacle_field.py`](robotek_evaluation/obstacle_field.py) and [`obstacle_geometry.py`](robotek_evaluation/obstacle_geometry.py) | Build the field by the rules. |
| [`open_lab.py`](robotek_evaluation/open_lab.py) | A lab for Open strategies written as a Python class. |
| [`sim_actuator_model.py`](robotek_evaluation/sim_actuator_model.py) and [`sim_scan_model.py`](robotek_evaluation/sim_scan_model.py) | Imitate our real servo, motor and LiDAR (which loses 4.3 % of its rays). |
| [`contact_recorder.py`](robotek_evaluation/contact_recorder.py) and [`contact_log.py`](robotek_evaluation/contact_log.py) | Record touches with walls in Gazebo. |
| [`config/real_car_v1.yaml`](config/real_car_v1.yaml) | Our car as we measured it. |

The big test runners we used for tuning, with newer car models, are **not part of this repository**.

## Run it

**The Obstacle lab**, from the main folder (Python with numpy and PyYAML; no ROS needed). First:

```bash
export PYTHONPATH=$(find src -name package.xml -printf '%h:')
```

One round, then 100 rounds without parking, then 100 with parking:

```bash
python3 -m robotek_evaluation.obstacle_lab --strategy robotek_obstacle_v3.strategy:Strategy --seed 2 --direction cw
```

```bash
python3 -m robotek_evaluation.obstacle_lab --strategy robotek_obstacle_v3.strategy:Strategy --layouts 0-9 --seeds 0-4 --workers 8
```

```bash
python3 -m robotek_evaluation.obstacle_lab --strategy robotek_obstacle_v3.strategy:Strategy --layouts 0-9 --seeds 0-4 --parking --workers 8
```

`--layouts` are arrangements of signs, each driven both ways; `--seeds` repeat them with different errors.

**A round in Gazebo** (Ubuntu 24.04, ROS 2 Jazzy, Gazebo, code built):

```bash
ros2 launch robotek_course obstacle_round.launch.py strategy:=robotek_obstacle_v3 seed:=0 direction:=ccw
```

```bash
ros2 run robotek_course score_obstacle
```

Rounds are saved in `~/robotek_runs/`. Their points are an **estimate**, not an official score.

## 📊 Results

**With the exact code of this repository** (Windows computer, the code's default settings and an earlier car model, not the car's own settings file); 100 rounds each:

* **Three laps, no parking space:** **100 of 100** correct, 109.7 s on average.
* **With the parking space:** **88 of 100** correct, 146.1 s on average. In 91 the car parked fully and parallel, in 2 partly, and in 7 it touched a limit (a round can park well and still fail for another reason). The lab used the *planned* parking, so **this does not describe the parking on the car**.

**The Open** (16 wall layouts, both directions, our latest car model). We repeated our team's measurement with our development tools, which use a development copy of the strategy (not identical to the code here):

* with complete LiDAR data: **160 of 160** correct without contact (the team had recorded 320 of 320);
* with the LiDAR gaps seen on the car: **229 of 320** without contact, 219 correct (the team had recorded about 75–80 %).

## How it improved

These are our team's records, in order. They use different car models, so **compare numbers only inside one row**:

| Step | What we learned |
| --- | --- |
| Fair simulation | The code only gets what the real car has |
| Measured car | Real servo, motor, camera and LiDAR added to the simulator |
| Obstacle v3, one idea at a time | From 145 to 156 correct of 200 with parking; in Gazebo, from 5 to 7 of 10 |
| Two ways of parking | Moves ending on a sensor, 195 of 200; planned moves, 35 of 200 |
| Parking space of our size | 197 against 173 of 200 |
| Steering fault detector | With simulated faults, from 86 to 99 and from 110 to 132 correct |
| Simpler Open | Without contact with LiDAR gaps, from 46 % to about 79 %; from 9 starting places, 864 of 864 with complete data |

**What the simulation did not show:** the steering that did not obey (two crashes), the USB dropping and clockwise parking on the real field.

## Tests

```bash
cd src/robotek_evaluation && python3 -m pytest test
```
