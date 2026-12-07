"""Phone teleop: serves index.html and turns POST /cmd into /cmd_vel.

One request gives one message and nothing is repeated here, so when the phone stops
sending (finger lifted, screen locked, Wi-Fi lost) the romi_bridge watchdog stops the motors.
"""
import json
import math
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MAX_V = 0.3  # m/s
MAX_W = 3.0  # rad/s
PAGE = Path(__file__).with_name("index.html")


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


def make_server(address, publish):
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
            if self.path == "/":
                self.reply(200, PAGE.read_bytes(), "text/html; charset=utf-8")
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

    import rclpy
    from geometry_msgs.msg import Twist

    rclpy.init()
    node = rclpy.create_node("web_teleop")
    pub = node.create_publisher(Twist, "cmd_vel", 10)

    def publish(v, w):
        msg = Twist()
        msg.linear.x, msg.angular.z = v, w
        pub.publish(msg)

    def stop(*_):
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, stop)
    server = make_server(("0.0.0.0", 8000), publish)
    print("web_teleop on port 8000", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        publish(0.0, 0.0)


if __name__ == "__main__":
    main()
