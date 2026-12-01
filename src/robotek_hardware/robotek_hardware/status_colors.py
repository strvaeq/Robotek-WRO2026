"""Which colour the two lights of the control board show. Our board's buzzer is broken, so the lights are the signal:

  starting up                    off
  ready: press the button        green, blinking
  button pressed (round running) blue
  battery low                    red, blinking (over everything else)
"""
OFF, RED, GREEN, BLUE = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)

READY = ('WAIT_START', 'WAIT_SENSORS')


def status_colors(state, battery_low, blink_on):
    """(left, right) colours as 0/1 triples; scale them by the brightness level.

    state: last /robotek/state ('' before the strategy publishes); blink_on: phase of the blink."""
    if battery_low:
        return (RED, RED) if blink_on else (OFF, OFF)
    if not state:
        return OFF, OFF
    if state in READY:
        return (GREEN, GREEN) if blink_on else (OFF, OFF)
    return BLUE, BLUE


def scaled(color, level):
    return tuple(int(c*level) for c in color)
