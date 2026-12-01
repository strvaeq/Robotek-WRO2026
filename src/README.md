[ Main page](../README.md#software)

<p align="center"><img src="https://img.shields.io/badge/The_software_of_Sami-6d28d9?style=for-the-badge" height="52" alt="The software of Sami"></p>

# The software of Sami

This folder has **all the code that makes Sami work**, in its final version, and its simulation. This guide tells you where everything is, how to run it and how it is built.

**Looking for how Sami drives?** Each challenge has its own guide with the real code:

* 🔓 [**Open Challenge guide**](OPEN_CHALLENGE/README.md)
* 🚨 [**Obstacle Challenge guide**](OBSTACLE_CHALLENGE/README.md)

**In this page:** [find your way](#folders) · [workspace architecture](#workspace) · [run it on the car](#run) · [how it is built](#architecture) · [testing](#testing) · [versions](#version) · [test plan](#limits)

---

<a id="folder-map"></a>

## 🗂️ Start here: what each folder is

There are two folders for the challenges and eight helpers. Each folder is a **ROS 2 package**: a group of code that is built and used together. Open a folder to see what is inside it.

| Folder | What it is for | Used on the real car? |
| --- | --- | :--: |
| 🔓 [`OPEN_CHALLENGE`](OPEN_CHALLENGE/README.md) | The guide of the Open and its program ([inside](OPEN_CHALLENGE/robotek_open/README.md#folder-map)) | ✅ |
| 🚨 [`OBSTACLE_CHALLENGE`](OBSTACLE_CHALLENGE/README.md) | The guide of the Obstacle and its program ([inside](OBSTACLE_CHALLENGE/robotek_obstacle_v3/README.md#folder-map)) | ✅ |
| 🧩 [`robotek_common`](robotek_common/README.md#folder-map) | Code both challenges share: Sami's measures and distance from the LiDAR | ✅ |
| 🚦 [`robotek_course`](robotek_course/README.md#folder-map) | Starts everything and connects a strategy to the car or the simulator | ✅ |
| 🔌 [`robotek_hardware`](robotek_hardware/README.md#folder-map) | One program for each part of the real car | ✅ |
| 🎛️ [`rrc_lite_driver`](rrc_lite_driver/README.md#folder-map) | Talks to the control board | ✅ |
| ✉️ [`rrc_lite_msgs`](rrc_lite_msgs/README.md#folder-map) | The messages of that board | ✅ |
| 📡 [`ldlidar_stl_ros2`](ldlidar_stl_ros2/README.md) | The **LiDAR maker's** driver: `ldlidar_driver/` talks to the sensor, `src/` and `include/` make it a ROS 2 program, `launch/` starts it, `rviz2/` and `scripts/` are its helpers. We did not write it | ✅ |
| 🤖 [`robotek_description`](robotek_description/README.md#folder-map) | The 3D description of the car | Both |
| 🌍 [`robotek_gazebo`](robotek_gazebo/README.md#folder-map) | The simulator and its practice fields | ❌ |
| 🧪 [`robotek_evaluation`](robotek_evaluation/README.md#folder-map) | Fast test labs and referees | ❌ |

> [!NOTE]
> The code folders keep the name `robotek_` because it is part of how the programs call each other.

---

<a id="folders"></a>

## 🗂️ Find your way

```text
src/
├── OPEN_CHALLENGE/          🔓 the decisions of the Open
├── OBSTACLE_CHALLENGE/      🚨 the decisions of the Obstacle
│
├── robotek_hardware/        talks to the real car: sensors, motor, servo, button
├── robotek_course/          starts everything; camera colour detection and shared pieces
├── robotek_common/          car measurements and distance from the LiDAR
│
├── ldlidar_stl_ros2/        the maker's LiDAR driver
├── rrc_lite_driver/         control board driver
├── rrc_lite_msgs/           messages of that driver
│
├── robotek_description/     3D model of the car for the simulator
├── robotek_gazebo/          the field in the Gazebo simulator
├── robotek_evaluation/      our simulation lab and judges
└── media/                   pictures of these guides
│
tools/                       install, run, calibrate, diagnose
```

Each folder has its own short guide. The word **`course`** in `robotek_course` comes from the training course where we first wrote this code; today it holds the files that start the car and pieces both challenges share.

* **The challenges:** [Open](OPEN_CHALLENGE/README.md) · [Obstacle](OBSTACLE_CHALLENGE/README.md)
* **The car:** [hardware](robotek_hardware/README.md) · [start-up](robotek_course/README.md) · [common](robotek_common/README.md)
* **Drivers:** [LiDAR](ldlidar_stl_ros2/README.md) (the maker's guide, untouched) · [board](rrc_lite_driver/README.md) · [board messages](rrc_lite_msgs/README.md)
* **Simulation:** [car model](robotek_description/README.md) · [field](robotek_gazebo/README.md) · [lab](robotek_evaluation/README.md)
* **Commands** are one level up, in [`tools`](../tools/README.md).

---


<a id="workspace"></a>
## Workspace architecture

The runtime path is:

```mermaid
flowchart TB
  subgraph Drivers["Device drivers"]
    L["ldlidar_stl_ros2"]
    R["rrc_lite_driver + rrc_lite_msgs"]
  end
  H["robotek_hardware"]
  C["robotek_course"]
  K["robotek_common"]
  O["robotek_open"]
  B["robotek_obstacle_v3"]
  L --> H
  R --> H
  H -- sensor topics --> O
  H -- sensor topics --> B
  O -- "/cmd_vel_raw" --> H
  B -- "/cmd_vel_raw" --> H
  C -. "launches and shared runtime helpers" .-> H
  C -. "Obstacle base and vision helpers" .-> B
  K --- O
  K --- B
  K --- C
```

---

<a id="run"></a>
## Run it on the car

The steps to prepare the memory card, install the code and set up the camera are in [how to run our code](../README.md#run). This table has all the commands, run **from the main folder**:

| To… | Command |
| --- | --- |
| Install and build (once) | `bash tools/setup-pi.sh` |
| Check the board, LiDAR, camera and permissions | `bash tools/setup-pi.sh --check` |
| Build again after changing code | `source /opt/ros/jazzy/setup.bash && colcon build --symlink-install` |
| Run the Open Challenge | `bash tools/car-run.sh open` |
| Run the Obstacle from the parking space | `bash tools/obstacle-round.sh` |
| Run only the Obstacle laps, from the lane | `bash tools/car-run.sh obstacle` |
| Start the Open when the car is switched on | `bash tools/car-autostart.sh on` (`status` to check it, `off` to remove it) |

Wait until the board lights **blink green**, then press the button to start. Press it again to stop. If the setup added you to new user groups, log out and in again. Some of its messages are in Spanish.

> [!CAUTION]
> The first time, put the car **on blocks, with the wheels in the air**.

---

<a id="architecture"></a>

## How it is built

Both challenges are written the same way:

1. a **node** brings in the sensor data;
2. **perception** turns raw data into a few facts ("the wall ahead is 1.2 m away");
3. the **mission**, plain Python, makes every decision with a **state machine**;
4. the answer is always the same: **a speed and a turn**, on the topic `/cmd_vel_raw`.

```mermaid
flowchart LR
  S["Sensors"] --> N["ROS node"] --> P["Perception"] --> M["Mission<br/>50 times a second"] --> B["base_adapter<br/>motor and servo"]
```

**Why this way:** only [`robotek_hardware`](robotek_hardware/README.md) knows about servos and motors. And because the decisions do not need ROS, we can run them on the car, in Gazebo or in our lab, and test them on any computer.

**What shaped the design:** we do not read the wheel encoder and have no position sensor, only LiDAR, gyroscope and camera; calibration happens after Start; the motor does not hold speeds below about 0.25 m/s; and the same small computer also has to move camera pictures.

![ROS 2 nodes and topics](../schemes/ros-nodes-detailed.svg)

**The nodes:**

| Node | What it does | What it publishes |
| --- | --- | --- |
| `ldlidar`, `scan_adapter` | Read the LiDAR, set 0° to the front and hide our own car | `/robotek/scan` |
| `pi_camera_publisher` | Takes the pictures | `/picam/image_raw/compressed` |
| `rrc_driver`, `imu_adapter` | Talk to the board; gyroscope | `/robotek/imu` |
| `rear_range` | Reads the rear sensor | `/robotek/rear_range_mm` |
| `gpio_button`, `start_button` | The Start and Stop button | `/start`, `/robotek/stop` |
| Strategy (Open or Obstacle) | **Decides** | `/cmd_vel_raw` |
| `base_adapter` | Turns speed and turn into motor and servo orders | orders to the board |
| `status_leds`, `battery_guard` | Board lights and low battery | `/robotek/battery_low` |

---

<a id="testing"></a>
<a id="simulation"></a>

## How we test

```mermaid
flowchart LR
  I["An idea, or a fault<br/>seen on the car"] --> L["Simulation lab<br/>many tracks"]
  L -- "not better" --> X["Drop it and<br/>write why"]
  L -- better --> V["Repeat with<br/>new tracks"] --> G["Gazebo"] --> R["Real car"]
  R -- "new fault" --> I
```

1. **Automatic tests** check the decisions, the sign detection, the safety nets and the unit conversions. GitHub builds the code and runs them after every change. To run one package on your computer (some tests need ROS 2):

```bash
cd src/OBSTACLE_CHALLENGE/robotek_obstacle_v3 && python3 -m pytest test
```

2. **Simulation lab** and **Gazebo:** how to use them and what they gave is in [the lab's guide](robotek_evaluation/README.md).
3. **The real car** has the last word.

What each challenge measured, what we tried and what we dropped: [Open tests](OPEN_CHALLENGE/README.md#testing) · [Obstacle tests](OBSTACLE_CHALLENGE/README.md#testing).

---

<a id="version"></a>

## 🧾 Versions

| Part | Versions |
| --- | --- |
| Open | We wrote five; only the fifth (**v5**) is in this code |
| Obstacle | Our first program, a second one and the **third (v3)**, which the car uses |

This code is the final version we tested on the car. It comes from our development repository (`robotek-learn`, commit `c5de794`). Afterwards we only removed references to our training course, moved each challenge into its own folder and rewrote the guides: **the logic and settings of both challenges did not change.** We also tried newer ideas, but we kept this version because it was the tested one. The surprise challenge is not included. Every change is in the [commit history](https://github.com/irdneea/Robotek-WRO2026-v12/commits/main).

<a id="limits"></a>

## Still on our test plan

A full round of the final Open, a full Obstacle round with the final parking moves, and clockwise parking.

📄 Licence: [MIT](../LICENSE) · Where each piece comes from: [credits](../README.md#credits)
