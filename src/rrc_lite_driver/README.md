[ Main page](../../README.md) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Official_drivers-6d28d9?style=for-the-badge" height="52" alt="Official drivers"></p>

#  rrc_lite_driver

**The driver of the control board** (Hiwonder RRC Lite). Through it we read the gyroscope, the battery and the buttons, and we move the motor, the servo and the lights. It is the **board's driver, kept as it was on the car**. Its messages are in [`rrc_lite_msgs`](../rrc_lite_msgs/README.md).

* **From the board to our code:** `/rrc/imu_raw` (gyroscope), `/rrc/button`, `/rrc/battery`. It also sends radio inputs that we do not use.
* **From our code to the board:** `/rrc/set_motor`, `/rrc/acker_servo/set_state` (steering), `/rrc/set_rgb` (lights), `/rrc/set_buzzer`, `/rrc/reset`.

**Settings** ([`config/controller_params.yaml`](config/controller_params.yaml)): `acker_channel: 1` is the steering servo, on port J4. `motor_type: -1` means **do not send a motor type**: with type 2 this motor ran out of control. The board appears as `/dev/rrc_lite` or `/dev/ttyACM0`.

```bash
ros2 launch rrc_lite_driver controller.launch.py
```

If the USB connection drops, this program can close and must be started again. It happened once because of electrical noise.

**Where it comes from:** it is based on [Hiwonder MentorPi](https://github.com/Hiwonder/MentorPi). See its [notice](NOTICE.md) and the [credits](../../README.md#credits).

---

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`rrc_lite_driver/`](rrc_lite_driver/) | **The program that talks to the control board.**<br>• [`rrc_driver.py`](rrc_lite_driver/rrc_driver.py): The ROS 2 node.<br>• [`rrc_lite_driver_sdk/`](rrc_lite_driver/rrc_lite_driver_sdk/): The board's communication code. |
| 📁 [`config/`](config/) | **Motor and servo settings of the board.** |
| 📁 [`launch/`](launch/) | **Starts the board program.** |
| 📁 `resource/` | One empty file with the package name. ROS 2 needs it to find the package, so do not delete it. |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`setup.py`](setup.py) | How Python installs the package: which files are copied and which commands (nodes) it creates. |
| 📄 [`setup.cfg`](setup.cfg) | A small setting that tells ROS 2 where to put those commands, so `ros2 run` can find them. |
| 📄 `__init__.py` (inside the code folders) | An empty or small file that tells Python the folder holds code. |

