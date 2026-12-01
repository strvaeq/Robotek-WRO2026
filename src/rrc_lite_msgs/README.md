[Main page](../../README.md) · [💻 Software guide](../README.md)

# 📨 rrc_lite_msgs

**The message types of the control board**, used by [its driver](../rrc_lite_driver/README.md) and by [`robotek_hardware`](../robotek_hardware/README.md). They are part of the board's driver, kept as it was ([notice](NOTICE.md)).

Our car uses:

* `MotorsState` and `MotorState`: motor speed;
* `SetAckerServoState`: steering servo position;
* `ButtonState`: the board's button;
* `RGBStates` and `RGBState`: the lights;
* `BuzzerState`: the beep at Start.

The other types come with the driver.

---

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`msg/`](msg/) | **The shape of each message the board sends or receives (motor, servo, button, lights…).** |
| 📁 [`srv/`](srv/) | **Questions a program can ask the board, with their answers.** |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`CMakeLists.txt`](CMakeLists.txt) | The build recipe for packages that are not installed with Python. |

