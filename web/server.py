"""Phone teleop and status page: POST /cmd becomes /cmd_vel, GET /status.json reports the robot.

One request gives one message and nothing is repeated here, so when the phone stops
sending (finger lifted, screen locked, Wi-Fi lost) the romi_bridge watchdog stops the motors.
"""
import json
import math
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MAX_V = 0.3  # m/s
MAX_W = 3.0  # rad/s
PAGES = {"/": "index.html", "/status": "status.html"}


def pi_status():
    """Read from the kernel, which the container shares with the Pi; None where unavailable."""
    out = {}
    for name, path, scale in (("pi_temp_c", "/sys/class/thermal/thermal_zone0/temp", 0.001),
                              ("uptime_s", "/proc/uptime", 1.0)):
        try:
            out[name] = float(Path(path).read_text().split()[0]) * scale
        except (OSError, ValueError):
            out[name] = None
    return out


def parse_cmd(body: bytes):
    """JSON {"v": m/s, "w": rad/s} -> clamped (v, w); ValueError on anything else."""
    try:
        data = json.loads(body)
        v, w = float(data["v"]), float(data["w"])
    except (KeyError, TypeError, OverflowError) as e:
        raise ValueError(f"bad command: {e}") from e
    if not (math.isfinite(v) and math.isfinite(w)):
        raise ValueError("bad command: not finite")
    return max(-MAX_V, min(MAX_V, v)), max(-MAX_W, min(MAX_W, w))


def make_server(address, publish, status=dict):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"  # keep the connection open between commands
        timeout = 10

        def reply(self, code, body=b"", content_type="text/plain"):
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path in PAGES:
                page = Path(__file__).with_name(PAGES[self.path])
                self.reply(200, page.read_bytes(), "text/html; charset=utf-8")
            elif self.path == "/status.json":
                body = json.dumps({**status(), **pi_status()}).encode()
                self.reply(200, body, "application/json")
            else:
                self.reply(404)

        def do_POST(self):
            # Requiring JSON keeps other web sites open on the phone from driving the robot.
            length = self.headers.get("Content-Length", "")
            if (self.path != "/cmd" or self.headers.get("Content-Type") != "application/json"
                    or not length.isdigit() or int(length) > 200):
                self.close_connection = True
                return self.reply(400)
            try:
                v, w = parse_cmd(self.rfile.read(int(length)))
            except ValueError:
                return self.reply(400)
            publish(v, w)
            self.reply(204)

        def log_message(self, *args):  # 10 requests/s would flood the log
            pass

    return ThreadingHTTPServer(address, Handler)


def main():
    import signal
    import threading

    import rclpy
    from geometry_msgs.msg import Twist
    from nav_msgs.msg import Odometry
    from sensor_msgs.msg import BatteryState
    from std_msgs.msg import UInt32

    from telemetry import Telemetry

    rclpy.init()
    node = rclpy.create_node("web_teleop")
    pub = node.create_publisher(Twist, "cmd_vel", 10)

    def publish(v, w):
        msg = Twist()
        msg.linear.x, msg.angular.z = v, w
        pub.publish(msg)

    telemetry = Telemetry()

    def on_odom(msg):
        p, q = msg.pose.pose.position, msg.pose.pose.orientation
        telemetry.odom(p.x, p.y, 2.0 * math.atan2(q.z, q.w))

    node.create_subscription(Odometry, "odom", on_odom, 10)
    node.create_subscription(BatteryState, "battery",
                             lambda m: telemetry.set("battery_v", m.voltage), 10)
    node.create_subscription(UInt32, "i2c_errors",
                             lambda m: telemetry.set("i2c_errors", m.data), 10)
    threading.Thread(target=rclpy.spin, args=(node,), daemon=True).start()

    def stop(*_):
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, stop)
    server = make_server(("0.0.0.0", 8000), publish, telemetry.snapshot)
    print("web_teleop on port 8000", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        publish(0.0, 0.0)


if __name__ == "__main__":
    main()
