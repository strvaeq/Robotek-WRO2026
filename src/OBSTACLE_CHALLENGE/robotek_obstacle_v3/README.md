[ Main page](../../../README.md)

# robotek_obstacle_v3

**The ROS 2 package of the Obstacle Challenge.** Its logic, files and results are explained in the **[Obstacle Challenge guide](../README.md)**.

---

<a id="folder-map"></a>

## 🗂️ What is inside this folder

| Folder or file | What it is |
| --- | --- |
| 📁 [`robotek_obstacle_v3/`](robotek_obstacle_v3/) | **The Obstacle program.**<br>• [`drive.py`](robotek_obstacle_v3/drive.py): ROS 2 connection: sensors in, speed and turn out.<br>• [`strategy.py`](robotek_obstacle_v3/strategy.py): Checks the data and calls the mission.<br>• [`mission.py`](robotek_obstacle_v3/mission.py): The states and the decisions.<br>• [`settings.py`](robotek_obstacle_v3/settings.py): Parameters.<br>• [`scene.py`](robotek_obstacle_v3/scene.py): One observation and the lane geometry.<br>• [`field.py`](robotek_obstacle_v3/field.py): Geometry of the field.<br>• [`localizer.py`](robotek_obstacle_v3/localizer.py): Where the car is, from the walls.<br>• [`perception.py`](robotek_obstacle_v3/perception.py): Finds possible signs in the LiDAR.<br>• [`corner.py`](robotek_obstacle_v3/corner.py): Plans the path through a corner.<br>• [`corner_table.py`](robotek_obstacle_v3/corner_table.py): Corner results calculated in advance (generated file).<br>• [`lot_exit.py`](robotek_obstacle_v3/lot_exit.py): Leaves the parking space.<br>• [`park_fixed.py`](robotek_obstacle_v3/park_fixed.py): The parking the car uses.<br>• [`park.py`](robotek_obstacle_v3/park.py): The first parking method.<br>• [`parking_search.py`](robotek_obstacle_v3/parking_search.py): The planner of that first method.<br>• [`steer_watch.py`](robotek_obstacle_v3/steer_watch.py): Notices when the steering does not answer.<br>• [`car.py`](robotek_obstacle_v3/car.py): Measures of the car used by this program.<br>• [`recording.py`](robotek_obstacle_v3/recording.py): Saves what happened in a round. |
| 📁 [`config/`](config/) | **Settings for our car.**<br>• [`car_picam.yaml`](config/car_picam.yaml): Laps without parking.<br>• [`car_picam_park_round.yaml`](config/car_picam_park_round.yaml): Full round with parking.<br>• [`car_picam_park_test.yaml`](config/car_picam_park_test.yaml): Parking test only. |
| 📁 [`test/`](test/) | **Automatic tests.** |
| 📁 `resource/` | One empty file with the package name. ROS 2 needs it to find the package, so do not delete it. |
| 📄 [`package.xml`](package.xml) | The ID card of the ROS 2 package: its name, version, licence and the packages it needs. |
| 📄 [`setup.py`](setup.py) | How Python installs the package: which files are copied and which commands (nodes) it creates. |
| 📄 [`setup.cfg`](setup.cfg) | A small setting that tells ROS 2 where to put those commands, so `ros2 run` can find them. |
| 📄 `__init__.py` (inside the code folders) | An empty or small file that tells Python the folder holds code. |

