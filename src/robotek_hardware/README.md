[Main page](../../README.md) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Hardware_nodes-6d28d9?style=for-the-badge" height="52" alt="Hardware nodes"></p>

# robotek_hardware

**This folder talks to the real car.** It translates between the sensors and motors and the simple language of our strategies: speed in metres per second, how much to turn, and a LiDAR where 0° is straight ahead.

![ROS 2 nodes](../../schemes/ros-nodes-detailed.svg)

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`robotek_hardware/`](robotek_hardware/) | **One small program per part of the real car.**<br>• [`base_adapter.py`](robotek_hardware/base_adapter.py): Turns "speed and turn" into motor and servo commands.<br>• [`mapping.py`](robotek_hardware/mapping.py): The unit conversions it uses.<br>• [`camera_publisher.py`](robotek_hardware/camera_publisher.py): Sends pictures from a USB camera.<br>• [`pi_camera_publisher.py`](robotek_hardware/pi_camera_publisher.py): Sends pictures from the Pi camera.<br>• [`scan_adapter.py`](robotek_hardware/scan_adapter.py): Turns the LiDAR scan so that 0 is straight ahead.<br>• [`imu_adapter.py`](robotek_hardware/imu_adapter.py): Puts the gyroscope readings in the car's axes.<br>• [`imu_axes.py`](robotek_hardware/imu_axes.py): Finds which gyroscope axis points up, forward and left.<br>• [`rear_range.py`](robotek_hardware/rear_range.py): Reads the rear distance sensor.<br>• [`gpio_button.py`](robotek_hardware/gpio_button.py): Reads the push button.<br>• [`start_button.py`](robotek_hardware/start_button.py): Turns the button press into the Start signal.<br>• [`status_colors.py`](robotek_hardware/status_colors.py): Which colour means which state.<br>• [`status_leds.py`](robotek_hardware/status_leds.py): Shows it on the board lights.<br>• [`battery_guard.py`](robotek_hardware/battery_guard.py): Warns when the battery is low.<br>• [`motor_driver.py`](robotek_hardware/motor_driver.py): Driver of our earlier motor board.<br>• [`servo_steer.py`](robotek_hardware/servo_steer.py): Moves only the steering, for bench tests. |
| 📁 [`config/`](config/) | **Calibration of our car.**<br>• [`robot.yaml`](config/robot.yaml): Servo, motor and sensor values. |
| 📁 [`patches/`](patches/) | **Small fixes needed to build the LiDAR maker's driver.** |
| 📁 [`test/`](test/) | **Automatic tests.** |
| 📁 `resource/` | One empty file with the package name. ROS 2 needs it to find the package, so do not delete it. |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`setup.py`](setup.py) | How Python installs the package: which files are copied and which commands (nodes) it creates. |
| 📄 [`setup.cfg`](setup.cfg) | A small setting that tells ROS 2 where to put those commands, so `ros2 run` can find them. |
| 📄 `__init__.py` (inside the code folders) | An empty or small file that tells Python the folder holds code. |

---

## What each program does

**Sensors:**

| File or part | Details |
| --- | --- |
| [`scan_adapter`](robotek_hardware/scan_adapter.py) | Tidies the LiDAR data and hides the points that hit our own car. |
| [`imu_adapter`](robotek_hardware/imu_adapter.py) | Turns the gyroscope's axes into the car's. |
| [`pi_camera_publisher`](robotek_hardware/pi_camera_publisher.py) | Reads the Pi camera. [`camera_publisher`](robotek_hardware/camera_publisher.py) is an alternative for a USB camera. |
| [`rear_range`](robotek_hardware/rear_range.py) | Reads the rear distance sensor. |
| [`gpio_button`](robotek_hardware/gpio_button.py) and [`start_button`](robotek_hardware/start_button.py) | First press starts, the next one stops. |

**Movement:**

* [`base_adapter`](robotek_hardware/base_adapter.py): turns *speed and turn* into motor speed and servo position.

**Warnings:**

* [`status_leds`](robotek_hardware/status_leds.py) with [`status_colors`](robotek_hardware/status_colors.py): green blinking is ready, blue is running, red blinking is low battery.
* [`battery_guard`](robotek_hardware/battery_guard.py): warns when to change the battery. It never stops the car.

**Helpers:** [`mapping.py`](robotek_hardware/mapping.py) (unit conversions), [`imu_axes`](robotek_hardware/imu_axes.py) and [`servo_steer`](robotek_hardware/servo_steer.py) (bench tools). [`motor_driver`](robotek_hardware/motor_driver.py) is for an older motor driver and **is not used**.

## Safety

`base_adapter` speeds up gently, limits the motor, limits how far the wheels turn and **stops the car if no new order arrives in 0.3 s**. A second button press also stops it.

> [!CAUTION]
> The first time, run the car **on blocks, with the wheels in the air**.

## Calibration of this car

The values are in [`config/robot.yaml`](config/robot.yaml), and its comments say how each one was measured:

* distance between axles: 0.1174 m (measured with a caliper);
* wheels straight: servo at 1403 µs, 20 µs per degree; limit ±19°;
* motor on port **M2**;
* motor turns per metre per second: 7.0 (the Obstacle command uses 8.0);
* LiDAR: 110° to each side, nothing closer than 0.12 m;
* gyroscope axes: front `-x`, left `+z`, up `+y`.

**If you change a motor, a gear, the servo or move a sensor, measure again.** For the steering use [`tools/steer_calibration.py`](../../tools/steer_calibration.py); for the gyroscope, `ros2 run robotek_hardware imu_axes`.

The board and the LiDAR get fixed names (`/dev/rrc_lite`, `/dev/ldlidar`) with [`tools/99-robotek.rules`](../../tools/99-robotek.rules); [`tools/setup-pi.sh`](../../tools/setup-pi.sh) installs it and gives your user the permissions.

## Tests

```bash
cd src/robotek_hardware && python3 -m pytest test
```

Some run on any computer; the node tests need ROS 2.
