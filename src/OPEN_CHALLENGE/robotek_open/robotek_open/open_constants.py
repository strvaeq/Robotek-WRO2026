"""Fixed values of the Open: where the LiDAR is, what counts as a line in the picture and the control rate.
They must match the 3D description of the car.
"""
from dataclasses import dataclass

from robotek_common import vehicle


@dataclass(frozen=True)
class OpenHardware:
    lidar_offset_x: float = vehicle.LIDAR_OFFSET_X


@dataclass(frozen=True)
class OpenSensors:
    vision_min_length: float = 40.0        # px: a shorter line is noise
    vision_min_confidence: float = 0.25    # how much longer one line must be than the other


HARDWARE = OpenHardware()
SENSORS = OpenSensors()
CONTROL_RATE = 50.0
