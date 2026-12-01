"""Clock for the stop at the end of a round.

The rules count real time on the field. In the simulator that is the simulation clock, which may run slower than
real time; on the car it is the normal clock.
"""


def mission_clock(sim_available, sim_seconds, wall_seconds):
    """
    Return ``(source, seconds)`` for the stop hold.

    ``source`` is ``'sim'`` when the ``/clock`` simulation time is being
    published (field-equivalent), otherwise ``'wall'``.
    """
    if sim_available:
        return 'sim', sim_seconds
    return 'wall', wall_seconds
