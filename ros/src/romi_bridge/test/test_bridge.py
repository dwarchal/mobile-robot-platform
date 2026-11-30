import math
import struct
import unittest

from romi_bridge import kinematics as k
from romi_bridge import protocol as p


class ProtocolTest(unittest.TestCase):
    def test_size(self):
        self.assertEqual(p.SIZE, 43)

    def test_unpack(self):
        raw = struct.pack("<6?hhH6H?14shh", 0, 0, 0, 1, 0, 0, 5, -5, 8170, 0, 0, 0, 0, 0, 0, 0, b"", 1234, -4321)
        s = p.unpack(raw)
        self.assertEqual(s.battery_mv, 8170)
        self.assertEqual((s.left_encoder, s.right_encoder), (1234, -4321))
        self.assertEqual(s.buttons, (True, False, False))

    def test_unpack_wrong_size(self):
        with self.assertRaises(ValueError):
            p.unpack(b"\0" * 10)

    def test_pack_motors_clamps(self):
        self.assertEqual(struct.unpack("<hh", p.pack_motors(999, -999)), (300, -300))

    def test_encoder_wrap(self):
        self.assertEqual(p.encoder_delta(-32768, 32767), 1)
        self.assertEqual(p.encoder_delta(32767, -32768), -1)
        self.assertEqual(p.encoder_delta(10, 4), 6)


class KinematicsTest(unittest.TestCase):
    def test_one_revolution(self):
        self.assertAlmostEqual(k.counts_to_m(1440), math.pi * 0.070)

    def test_twist_split(self):
        l, r = k.twist_to_wheels(0.2, 0.0)
        self.assertEqual((l, r), (0.2, 0.2))
        l, r = k.twist_to_wheels(0.0, 1.0, track=0.2)
        self.assertEqual((l, r), (-0.1, 0.1))

    def test_straight(self):
        pose = k.integrate(k.Pose(), 0.1, 0.1)
        self.assertAlmostEqual(pose.x, 0.1)
        self.assertAlmostEqual(pose.theta, 0.0)

    def test_spin_in_place(self):
        t = 0.141
        pose = k.integrate(k.Pose(), -t * math.pi / 4, t * math.pi / 4, track=t)
        self.assertAlmostEqual(pose.theta, math.pi / 2)
        self.assertAlmostEqual(pose.x, 0.0)


if __name__ == "__main__":
    unittest.main()
