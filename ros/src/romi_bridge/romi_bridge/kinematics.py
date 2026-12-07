"""Differential-drive kinematics and odometry (pure Python, no ROS, unit-tested)."""
import math
from dataclasses import dataclass

# Romi chassis: 70 mm wheels, 12 CPR encoders on a 120:1 motor -> 1440 counts/rev (nominal;
# hand check 2026-12-07, 10 turns: left 1437.6, right 1435.4, within 0.3 %).
# Track width 141 mm: agrees with a 3-turn spin on the floor (same day, by eye).
WHEEL_DIAMETER_M = 0.070
COUNTS_PER_REV = 1440.0
TRACK_WIDTH_M = 0.141


def counts_to_m(counts: float) -> float:
    return counts / COUNTS_PER_REV * math.pi * WHEEL_DIAMETER_M


def twist_to_wheels(v: float, w: float, track: float = TRACK_WIDTH_M):
    """(linear m/s, angular rad/s) -> (left, right) wheel speed in m/s."""
    return v - w * track / 2.0, v + w * track / 2.0


@dataclass
class Pose:
    x: float = 0.0
    y: float = 0.0
    theta: float = 0.0


def integrate(pose: Pose, d_left_m: float, d_right_m: float, track: float = TRACK_WIDTH_M) -> Pose:
    """Midpoint odometry update from the distance each wheel travelled."""
    d = (d_left_m + d_right_m) / 2.0
    dth = (d_right_m - d_left_m) / track
    mid = pose.theta + dth / 2.0
    return Pose(pose.x + d * math.cos(mid), pose.y + d * math.sin(mid), pose.theta + dth)
