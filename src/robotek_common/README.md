[Main page](../../README.md) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Common_library-6d28d9?style=for-the-badge" height="52" alt="Common library"></p>

# robotek_common

**Shared code without ROS nodes**, used by the strategies, the car and the simulator.

* [`vehicle.py`](robotek_common/vehicle.py): the size of the car and where each sensor is. It must match the 3D model in [`robotek_description`](../robotek_description/README.md).
* [`lidar_odometry.py`](robotek_common/lidar_odometry.py): **how far the car has moved, without using the encoder**.

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`robotek_common/`](robotek_common/) | **The shared code.**<br>• [`vehicle.py`](robotek_common/vehicle.py): Measures of Sami and where each sensor is. They must match the 3D description.<br>• [`lidar_odometry.py`](robotek_common/lidar_odometry.py): Estimates the distance driven by comparing two LiDAR scans. |
| 📁 `resource/` | One empty file with the package name. ROS 2 needs it to find the package, so do not delete it. |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`setup.py`](setup.py) | How Python installs the package: which files are copied and which commands (nodes) it creates. |
| 📄 [`setup.cfg`](setup.cfg) | A small setting that tells ROS 2 where to put those commands, so `ros2 run` can find them. |
| 📄 `__init__.py` (inside the code folders) | An empty or small file that tells Python the folder holds code. |

---

##  Measuring distance with the LiDAR

Each LiDAR scan is compared with the one before. The gyroscope says how much the car turned, and the walls (which are straight) show how much it moved. If the two scans cannot be matched, it uses the speed we asked for.

```mermaid
flowchart LR
  A["Previous scan"] --> C["Line up the walls"]
  B["New scan and<br/>gyroscope turn"] --> C
  C --> D{"Do they match?"}
  D -- yes --> E["Distance from<br/>the walls"]
  D -- no --> F["Distance from<br/>the asked speed"]
```

> [!NOTE]
> The Obstacle strategy keeps its own copy of the car's measures in `car.py`, because its corner table was calculated with them. They differ from `vehicle.py` by at most 1.4 mm.
