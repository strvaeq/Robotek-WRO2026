"""Warns when the battery should be changed (below 6.8 V by default). It never stops the car.

It reads /rrc/battery and, after several low readings in a row, publishes /robotek/battery_low so the board lights
blink red. The warning stays until the car is started again with a charged battery.
6.8 V is 3.4 V per cell of the 2-cell battery; below about 3.0 V per cell the cells are damaged.

  ros2 launch robotek_course car.launch.py strategy:=robotek_open executable:=open_v5 battery_guard:=false   # off
  ros2 launch robotek_course car.launch.py strategy:=robotek_open executable:=open_v5 battery_min_v:=7.0     # other limit
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_msgs.msg import Bool, UInt16

from .mapping import LowVoltage


class BatteryGuard(Node):
    def __init__(self):
        super().__init__('battery_guard')
        min_v = float(self.declare_parameter('min_voltage', 6.8).value)
        confirm = int(self.declare_parameter('confirm_samples', 5).value)
        self.low = LowVoltage(min_v, confirm)
        self.warned = False
        self.low_pub = self.create_publisher(
            Bool, '/robotek/battery_low', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.create_subscription(UInt16, '/rrc/battery', self.on_battery, 10)
        self.get_logger().info(f'Battery guard: red blinking below {min_v:.2f} V '
                               f'({confirm} consecutive readings); it does not stop the car.')

    def on_battery(self, msg):
        volts = msg.data/1000.
        if self.low.update(volts) and not self.warned:
            self.warned = True
            self.low_pub.publish(Bool(data=True))
            self.get_logger().warning(f'Battery {volts:.2f} V < {self.low.min_v:.2f} V: '
                                      'change it before the next round (the car keeps going).')


def main(args=None):
    rclpy.init(args=args)
    node = BatteryGuard()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):   # Ctrl+C in Jazzy
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
