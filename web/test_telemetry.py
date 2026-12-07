import unittest

from telemetry import Telemetry


class TelemetryTest(unittest.TestCase):
    def setUp(self):
        self.now = 0.0
        self.t = Telemetry(clock=lambda: self.now)

    def drive(self, x, heading=0.0, dt=0.25):
        self.now += dt
        self.t.odom(x, 0.0, heading)

    def test_no_data(self):
        s = self.t.snapshot()
        self.assertIsNone(s["battery_v"])
        self.assertIsNone(s["moving"])

    def test_speed_and_distance(self):
        self.drive(0.0)
        self.drive(0.05)
        s = self.t.snapshot()
        self.assertAlmostEqual(s["speed"], 0.2)
        self.assertAlmostEqual(s["distance_m"], 0.05)
        self.assertTrue(s["moving"])

    def test_standing_and_heading_wrap(self):
        self.drive(0.0, 3.14159)
        self.drive(0.0, -3.14159)
        self.assertFalse(self.t.snapshot()["moving"])

    def test_old_data_disappears(self):
        self.t.set("battery_v", 7.4)
        self.now += 10
        self.assertIsNone(self.t.snapshot()["battery_v"])

    def test_bridge_restart_adds_no_distance(self):
        self.drive(2.0)
        self.drive(0.0, dt=10)  # odometry starts again from zero
        self.assertEqual(self.t.snapshot()["distance_m"], 0.0)


if __name__ == "__main__":
    unittest.main()
