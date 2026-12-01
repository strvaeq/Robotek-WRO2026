"""The Obstacle field used by the simulator (see robotek_evaluation.obstacle_field).

It is only for the simulation. The strategy never uses it: the car does not know where the signs are, it has to
see them.
"""
from robotek_evaluation.obstacle_field import (PARKING_LOT, SPAWN_PROGRESS, build_world,  # noqa: F401
                                               regulation_signs)
