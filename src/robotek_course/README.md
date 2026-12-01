[Main page](../../README.md) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Launch_and_rounds-6d28d9?style=for-the-badge" height="52" alt="Launch and rounds"></p>

# robotek_course

**This folder starts everything.** It has the files that launch the car or the simulator, and pieces that both challenges share, like the camera colour detection. **The car needs it.** The name `course` comes from the training course where we first wrote it.

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`launch/`](launch/) | **Files that start several programs at once.**<br>• [`car.launch.py`](launch/car.launch.py): The real car: the hardware programs and one strategy.<br>• [`sim.launch.py`](launch/sim.launch.py): The simulator: Gazebo, the field, the car and its sensors.<br>• [`round.launch.py`](launch/round.launch.py): One Open round in the simulator, with a referee.<br>• [`obstacle_round.launch.py`](launch/obstacle_round.launch.py): One Obstacle round in the simulator, with a referee. |
| 📁 [`robotek_course/`](robotek_course/) | **Code that connects a strategy to the car or the simulator.**<br>• [`base.py`](robotek_course/base.py): The base of an Open strategy.<br>• [`obstacle_base.py`](robotek_course/obstacle_base.py): The base of an Obstacle strategy.<br>• [`vision.py`](robotek_course/vision.py): Measures the blue and orange floor lines in a picture.<br>• [`obstacle_vision.py`](robotek_course/obstacle_vision.py): Finds the signs: LiDAR groups plus camera colours.<br>• [`obstacle_field.py`](robotek_course/obstacle_field.py): The Obstacle field used by the simulator.<br>• [`watchdog.py`](robotek_course/watchdog.py): Brakes when a sensor goes quiet.<br>• [`viz.py`](robotek_course/viz.py): Draws in RViz what the LiDAR tells the strategy.<br>• [`round_recorder.py`](robotek_course/round_recorder.py): Records an Open round and decides when it ends.<br>• [`obstacle_round_recorder.py`](robotek_course/obstacle_round_recorder.py): The same for an Obstacle round.<br>• [`round_reporter.py`](robotek_course/round_reporter.py): Live report of a round on the real car.<br>• [`score.py`](robotek_course/score.py): Scores a recorded Open round.<br>• [`score_obstacle.py`](robotek_course/score_obstacle.py): Scores a recorded Obstacle round.<br>• [`keyboard_drive.py`](robotek_course/keyboard_drive.py): Drives the car with the keyboard.<br>• [`minisim.py`](robotek_course/minisim.py): A very small simulator in plain Python. |
| 📁 [`test/`](test/) | **Automatic tests.** |
| 📁 `resource/` | One empty file with the package name. ROS 2 needs it to find the package, so do not delete it. |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`setup.py`](setup.py) | How Python installs the package: which files are copied and which commands (nodes) it creates. |
| 📄 [`setup.cfg`](setup.cfg) | A small setting that tells ROS 2 where to put those commands, so `ros2 run` can find them. |
| 📄 `__init__.py` (inside the code folders) | An empty or small file that tells Python the folder holds code. |

---

## Start files (in `launch/`)

| File or part | Details |
| --- | --- |
| [`car.launch.py`](launch/car.launch.py) | **the real car**, with its drivers and one strategy. |
| [`sim.launch.py`](launch/sim.launch.py) | The car in the Gazebo simulator. |
| [`round.launch.py`](launch/round.launch.py) | One Open round in the simulator, with a referee. |
| [`obstacle_round.launch.py`](launch/obstacle_round.launch.py) | One Obstacle round in the simulator, on a random field. |

You normally do not type these: [`tools/car-run.sh`](../../tools/car-run.sh) does it for you.

> [!IMPORTANT]
> `car.launch.py` starts **no strategy** unless you name one (`strategy:=robotek_open executable:=open_v5` or `strategy:=robotek_obstacle_v3`). `car-run.sh` already does. To see every option: `ros2 launch robotek_course car.launch.py --show-args`. Some old comments mention an earlier motor driver; today the car uses the control board.

## The code

**Used on the car:**

| File or part | Details |
| --- | --- |
| [`obstacle_vision.py`](robotek_course/obstacle_vision.py) | Finds red and green shapes and pairs them with LiDAR objects. |
| [`base.py`](robotek_course/base.py), [`obstacle_base.py`](robotek_course/obstacle_base.py) | Shared base of the strategies. |
| [`watchdog.py`](robotek_course/watchdog.py) | Brakes if a sensor goes quiet. |
| [`vision.py`](robotek_course/vision.py) | Measures the blue and orange lines. |
| [`round_reporter.py`](robotek_course/round_reporter.py) | Optional live report in the terminal. |
| [`keyboard_drive.py`](robotek_course/keyboard_drive.py) | Drive by keyboard to place the car. |

**Only for simulation:** [`round_recorder.py`](robotek_course/round_recorder.py) and [`obstacle_round_recorder.py`](robotek_course/obstacle_round_recorder.py) (record a round), [`score.py`](robotek_course/score.py) and [`score_obstacle.py`](robotek_course/score_obstacle.py) (score it), [`obstacle_field.py`](robotek_course/obstacle_field.py) (builds the field), [`minisim.py`](robotek_course/minisim.py) (a small simulator) and [`viz.py`](robotek_course/viz.py) (drawings in RViz).

```bash
cd src/robotek_course && python3 -m pytest test
```
