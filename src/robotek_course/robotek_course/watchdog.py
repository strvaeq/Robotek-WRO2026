"""Brakes when a sensor stops sending data.

If the LiDAR or the gyroscope stop (a loose cable or a driver that crashed), the car would keep driving with old
data. ``SensorWatchdog`` notices it so the node can send speed zero until data arrives again.
"""


class SensorWatchdog:
    def __init__(self, scan_max_age=0.35, imu_max_age=0.2):
        self.scan_max_age, self.imu_max_age = scan_max_age, imu_max_age
        self.scan_time = self.imu_time = None

    def scan(self, now):
        self.scan_time = now

    def imu(self, now):
        self.imu_time = now

    def stale(self, now):
        """True when a sensor has never published or its last message is older than its limit (seconds)."""
        return any(last is None or now - last > limit
                   for last, limit in ((self.scan_time, self.scan_max_age), (self.imu_time, self.imu_max_age)))
