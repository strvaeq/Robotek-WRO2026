[🏠 Main page](../README.md#software) · [💻 Software guide](../src/README.md)

<p align="center"><img src="https://img.shields.io/badge/Tools_for_the_car-6d28d9?style=for-the-badge" height="52" alt="Tools for the car"></p>

# 🛠️ Tools

These are commands to set up, start and check the car, the same ones we use on the car. Run them **from the main folder**. The `.sh` ones run on the Raspberry Pi.

## ⭐ To use the car

| File or part | Details |
| --- | --- |
| [`setup-pi.sh`](setup-pi.sh) | Prepares a new Raspberry Pi (only once). With `--check` it only checks. It uses [`install-ubuntu.sh`](install-ubuntu.sh) to install ROS 2, and [`99-robotek.rules`](99-robotek.rules) to give the board and the LiDAR fixed names. |
| [`car-run.sh`](car-run.sh) | **Starts a challenge:** `open` or `obstacle` |
| [`obstacle-round.sh`](obstacle-round.sh) | Our final Obstacle command (from the parking space). |
| [`car-clean.sh`](car-clean.sh) | Stops anything left running and stops the motor. |
| [`car-autostart.sh`](car-autostart.sh) | Starts the car when it is switched on. It always waits for the button. |

## 🔍 To calibrate or find problems

| File or part | Details |
| --- | --- |
| [`steer_calibration.py`](steer_calibration.py) | Measures how much the wheels really turn. |
| [`open_monitor.py`](open_monitor.py) | Shows what the Open sees and decides. |
| [`open-debug-run.sh`](open-debug-run.sh) | Records an Open test **without the button**. |

> [!CAUTION]
> With `open-debug-run.sh` the car **moves by itself**.

| File | What it does |
| --- | --- |
| [`plot-crash.py`](plot-crash.py) | Draws what happened in a crash of the Open |
| [`lidar-raw-check.py`](lidar-raw-check.py) | Checks whether the LiDAR loses data |
| [`keyboard_racing.py`](keyboard_racing.py) ([`.sh`](keyboard_racing.sh), [`.ps1`](keyboard_racing.ps1)) | Drives the car from a computer to place it. Not used in rounds |
| [`macos_env.sh`](macos_env.sh), [`make_mat_texture.py`](make_mat_texture.py) | ROS on a Mac; the floor of the simulator |

## 🖼️ Only for the documentation

The car does not use these. The files `make_*.py` draw our charts and pictures, and [`build_journal.py`](build_journal.py) makes the printable PDF.
