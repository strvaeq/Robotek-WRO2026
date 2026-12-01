[ Main page](../../README.md) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Gazebo_worlds-6d28d9?style=for-the-badge" height="52" alt="Gazebo worlds"></p>

# robotek_gazebo

**The competition field inside the Gazebo simulator.** The real car does not use it.

<p align="center"><img src="../../v-photos/version-12/simulation.jpg" width="75%" alt="The field in Gazebo"></p>

| File or part | Details |
| --- | --- |
| [`worlds/`](worlds) | Open fields with different lane widths. Obstacle fields are **created** from a number (a "seed") by [`obstacle_field.py`](../robotek_evaluation/robotek_evaluation/obstacle_field.py). |
| [`models/`](models) | The floor mat. We drew it ourselves with [`tools/make_mat_texture.py`](../../tools/make_mat_texture.py). |
| [`config/robotek_bridge.yaml`](config/robotek_bridge.yaml) | Which messages pass between Gazebo and ROS 2. |
| [`launch/robotek_sim.launch.py`](launch/robotek_sim.launch.py) | Starts Gazebo with the car. |

The walls have a contact sensor, so the simulated judge knows if the car touched them.

```bash
ros2 launch robotek_course sim.launch.py
```

How we use it: [simulation guide](../robotek_evaluation/README.md).

---

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`worlds/`](worlds/) | **Practice fields for the Gazebo simulator, each with different inner walls.** |
| 📁 [`models/`](models/) | **The floor mat of the simulator (our own drawing).** |
| 📁 [`launch/`](launch/) | **Starts Gazebo and connects it to ROS 2.** |
| 📁 [`config/`](config/) | **Which messages pass between Gazebo and ROS 2, and the simulator window.** |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`CMakeLists.txt`](CMakeLists.txt) | The build recipe for packages that are not installed with Python. |

