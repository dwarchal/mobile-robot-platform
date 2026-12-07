"""Off-the-shelf stage of the driver (M1): ROS 2 <-> Romi I2C slave, in Python.

/cmd_vel -> motor power over I2C, encoders -> /odom, plus /battery and /i2c_errors at 1 Hz. This node is deliberately simple and
is replaced step by step by C++ (see README "M4 - replacement order").
"""
import math
import time

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import BatteryState
from smbus2 import SMBus, i2c_msg
from std_msgs.msg import UInt32

from . import kinematics as kin
from . import protocol as proto

# The AVR's I2C slave cannot handle a transfer that follows a write too quickly. Pololu's own
# Pi code (pololu-rpi-slave-arduino-library, pi/a_star.py) waits 100 us after every write.
I2C_PAUSE_S = 0.0001


class RomiBridge(Node):
    def __init__(self):
        super().__init__("romi_bridge")
        self.declare_parameter("i2c_bus", 1)
        self.declare_parameter("rate_hz", 50.0)
        self.declare_parameter("cmd_timeout_s", 0.5)
        # Motor power units per m/s; first estimate from the unloaded AutoTest run
        # (power 100 ~ 1400 counts/s ~ 0.21 m/s). To be calibrated on the floor.
        self.declare_parameter("motor_units_per_mps", 467.0)
        self.declare_parameter("track_width_m", kin.TRACK_WIDTH_M)

        self.bus = SMBus(self.get_parameter("i2c_bus").value)
        self.units = self.get_parameter("motor_units_per_mps").value
        self.track = self.get_parameter("track_width_m").value
        self.timeout = self.get_parameter("cmd_timeout_s").value

        self.pose = kin.Pose()
        self.last_enc = None
        self.target = (0.0, 0.0)
        self.last_cmd = self.get_clock().now()
        self.i2c_errors = 0
        self.ticks = 0
        self.battery_mv = None

        self.create_subscription(Twist, "cmd_vel", self.on_cmd, 10)
        self.odom_pub = self.create_publisher(Odometry, "odom", 10)
        self.battery_pub = self.create_publisher(BatteryState, "battery", 10)
        self.errors_pub = self.create_publisher(UInt32, "i2c_errors", 10)
        self.create_timer(1.0 / self.get_parameter("rate_hz").value, self.tick)
        self.create_timer(1.0, self.report)

    def on_cmd(self, msg: Twist):
        self.target = kin.twist_to_wheels(msg.linear.x, msg.angular.z, self.track)
        self.last_cmd = self.get_clock().now()

    def read_status(self) -> proto.Status:
        write = i2c_msg.write(proto.I2C_ADDRESS, [0])
        read = i2c_msg.read(proto.I2C_ADDRESS, proto.SIZE)
        self.bus.i2c_rdwr(write)  # two transactions, not one with a repeated start
        time.sleep(I2C_PAUSE_S)
        self.bus.i2c_rdwr(read)
        return proto.unpack(bytes(read))

    def write_motors(self, left_mps: float, right_mps: float):
        payload = proto.pack_motors(left_mps * self.units, right_mps * self.units)
        self.bus.i2c_rdwr(i2c_msg.write(proto.I2C_ADDRESS, [proto.OFFSET_MOTORS, *payload]))
        time.sleep(I2C_PAUSE_S)

    def report(self):
        self.errors_pub.publish(UInt32(data=self.i2c_errors))
        if self.battery_mv is not None:
            self.battery_pub.publish(BatteryState(voltage=self.battery_mv / 1000.0))
            self.battery_mv = None  # publish again only after a new successful read

    def tick(self):
        self.ticks += 1
        try:
            self.cycle()
        except OSError as e:
            # The Pi's I2C controller occasionally returns EIO (clock stretching); skip the cycle.
            self.i2c_errors += 1
            if self.i2c_errors in (1, 10) or self.i2c_errors % 100 == 0:
                self.get_logger().warn(f"I2C error {e}; {self.i2c_errors} in {self.ticks} cycles")

    def cycle(self):
        age = (self.get_clock().now() - self.last_cmd).nanoseconds * 1e-9
        left, right = self.target if age < self.timeout else (0.0, 0.0)  # watchdog
        self.write_motors(left, right)

        st = self.read_status()
        self.battery_mv = st.battery_mv
        if self.last_enc is not None:
            dl = kin.counts_to_m(proto.encoder_delta(st.left_encoder, self.last_enc[0]))
            dr = kin.counts_to_m(proto.encoder_delta(st.right_encoder, self.last_enc[1]))
            self.pose = kin.integrate(self.pose, dl, dr, self.track)
        self.last_enc = (st.left_encoder, st.right_encoder)

        odom = Odometry()
        odom.header.stamp = self.get_clock().now().to_msg()
        odom.header.frame_id = "odom"
        odom.child_frame_id = "base_link"
        odom.pose.pose.position.x = self.pose.x
        odom.pose.pose.position.y = self.pose.y
        odom.pose.pose.orientation.z = math.sin(self.pose.theta / 2.0)
        odom.pose.pose.orientation.w = math.cos(self.pose.theta / 2.0)
        self.odom_pub.publish(odom)


def main():
    rclpy.init()
    node = RomiBridge()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):  # SIGINT / SIGTERM
        pass
    except Exception:
        if rclpy.ok():  # during shutdown an in-flight publish may fail; that is expected
            raise
    finally:
        try:
            node.write_motors(0.0, 0.0)
        except OSError:
            pass
        rclpy.try_shutdown()
