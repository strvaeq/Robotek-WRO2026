[Main page](../../README.md) · [💻 Software guide](../README.md)

<p align="center"><img src="https://img.shields.io/badge/Robot_description-6d28d9?style=for-the-badge" height="52" alt="Robot description"></p>

# robotek_description

**The 3D model of the car that ROS and Gazebo use.** On the real car it only helps to see it in **RViz**; in the simulator, Gazebo builds the car from it.

| File or part | Details |
| --- | --- |
| [`urdf/`](urdf/robotek.urdf.xacro) | The parts of the car, how they join and where the sensors are. |
| [`meshes/`](meshes) | The shapes: base, electronics box, camera and support, Raspberry Pi, control board and servo. GitHub shows each `.stl` in 3D. |
| [`rviz/`](rviz) | The RViz view. |

<p align="center">
  <img src="../../v-photos/version-12/sami-version-12.jpg" height="260" alt="Sami">
  <img src="../../v-photos/version-12/underside-today.jpg" height="260" alt="Sami from below">
</p>

The sensor positions must match [`robotek_common/vehicle.py`](../robotek_common/robotek_common/vehicle.py).

---

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`urdf/`](urdf/) | **The 3D description of the car that ROS and the simulator read.**<br>• [`robotek.urdf.xacro`](urdf/robotek.urdf.xacro): Its parts, sizes, joints and sensors. |
| 📁 [`meshes/`](meshes/) | **The 3D shapes (STL) used by that description.** |
| 📁 [`rviz/`](rviz/) | **Saved views of RViz, the program that shows what the car senses.** |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`CMakeLists.txt`](CMakeLists.txt) | The build recipe for packages that are not installed with Python. |

