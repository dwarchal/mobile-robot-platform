"""Wire format of the Pololu RomiRPiSlaveDemo firmware (I2C slave at address 20).

Mirrors `struct Data` in firmware/RomiRPiSlave/RomiRPiSlave.ino. AVR packs it with no
padding and little-endian, so this is a plain `<` struct of 43 bytes.
"""
import struct
from dataclasses import dataclass

I2C_ADDRESS = 20

# yellow green red | buttonA buttonB buttonC | leftMotor rightMotor | battery mV |
# analog[6] | playNotes | notes[14] | leftEncoder rightEncoder
_FORMAT = "<6?hhH6H?14shh"
SIZE = struct.calcsize(_FORMAT)  # 43

# Byte offsets of the fields written by the master.
OFFSET_MOTORS = 6        # leftMotor, rightMotor (int16 each)
MOTOR_LIMIT = 300        # Romi32U4Motors::setSpeeds accepts -300..300


@dataclass
class Status:
    buttons: tuple
    battery_mv: int
    left_encoder: int   # int16, wraps
    right_encoder: int  # int16, wraps


def unpack(raw: bytes) -> Status:
    if len(raw) != SIZE:
        raise ValueError(f"expected {SIZE} bytes, got {len(raw)}")
    f = struct.unpack(_FORMAT, raw)
    return Status(buttons=f[3:6], battery_mv=f[8], left_encoder=f[-2], right_encoder=f[-1])


def pack_motors(left: int, right: int) -> bytes:
    """Payload to write at OFFSET_MOTORS; values are clamped to the allowed range."""
    clamp = lambda v: max(-MOTOR_LIMIT, min(MOTOR_LIMIT, int(round(v))))
    return struct.pack("<hh", clamp(left), clamp(right))


def encoder_delta(new: int, old: int) -> int:
    """Difference of two int16 counters, correct across wrap-around."""
    d = (new - old) & 0xFFFF
    return d - 0x10000 if d >= 0x8000 else d
