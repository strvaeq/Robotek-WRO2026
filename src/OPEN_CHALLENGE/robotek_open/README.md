[ Main page](../../../README.md)

# robotek_open

**The ROS 2 package of the Open Challenge (v5).** Its logic, files and results are explained in the **[Open Challenge guide](../README.md)**.

---

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`robotek_open/`](robotek_open/) | **The Open program.**<br>• [`v5/`](robotek_open/v5/): The version that drives: `mission.py` (decisions), `scene.py` (what the LiDAR says), `node.py` (ROS 2 connection), `settings.py`, `recording.py`, `crash_watch.py`.<br>• [`open_vision.py`](robotek_open/open_vision.py): Decides the direction from the floor lines.<br>• [`open_constants.py`](robotek_open/open_constants.py): Fixed values.<br>• [`open_mission_clock.py`](robotek_open/open_mission_clock.py): The clock of the final stop.<br>• [`open_recording.py`](robotek_open/open_recording.py): Saves what happened in a round. |
| 📁 [`config/`](config/) | **Settings for our car.**<br>• [`car_picam.yaml`](config/car_picam.yaml): Values used with the Pi camera. |
| 📁 [`test/`](test/) | **Automatic tests.** |
| 📁 `resource/` | One empty file with the package name. ROS 2 needs it to find the package, so do not delete it. |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`setup.py`](setup.py) | How Python installs the package: which files are copied and which commands (nodes) it creates. |
| 📄 [`setup.cfg`](setup.cfg) | A small setting that tells ROS 2 where to put those commands, so `ros2 run` can find them. |
| 📄 `__init__.py` (inside the code folders) | An empty or small file that tells Python the folder holds code. |

