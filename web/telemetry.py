"""State behind the status page (pure Python, no ROS). Written by ROS callbacks, read by HTTP."""
import math
import threading
import time

STALE_S = 3.0    # older data is shown as missing
WINDOW_S = 0.2   # speed is measured over at least this long


class Telemetry:
    def __init__(self, clock=time.monotonic):
        self.clock = clock
        self.lock = threading.Lock()
        self.values = {}  # name -> (value, time received)
        self.ref = None   # (time, x, y, heading) at the start of the speed window
        self.distance = 0.0

    def set(self, name, value):
        with self.lock:
            self.values[name] = (value, self.clock())

    def odom(self, x, y, heading):
        with self.lock:
            now = self.clock()
            if self.ref is None or now - self.ref[0] > STALE_S:  # first sample or bridge restart
                self.ref = (now, x, y, heading)
                return
            t0, x0, y0, h0 = self.ref
            if now - t0 < WINDOW_S:
                return
            step = math.hypot(x - x0, y - y0)
            turn = math.remainder(heading - h0, math.tau)
            self.distance += step
            self.values["speed"] = (step / (now - t0), now)
            self.values["turn_rate"] = (turn / (now - t0), now)
            self.ref = (now, x, y, heading)

    def snapshot(self):
        """Fresh values only; None means no data."""
        with self.lock:
            now = self.clock()
            out = {name: None for name in ("battery_v", "speed", "turn_rate", "i2c_errors")}
            out.update({n: v for n, (v, t) in self.values.items() if now - t <= STALE_S})
            out["moving"] = (None if out["speed"] is None
                             else out["speed"] > 0.01 or abs(out["turn_rate"]) > 0.1)
            out["distance_m"] = self.distance
            return out
