import math
import logging
from configs.log_config import setup_logging

setup_logging()

logger = logging.getLogger(__name__)

class SimpleLogger:
    def __init__(self):
        self.last_message = None

    def log_old(self, message):
        self.last_message = message
        print(f"LOG: {self.last_message}")

class Sphere:
    def __init__(self, radius, secret):
        if not isinstance(radius, (int, float)):
            raise TypeError("Radius must be a number")

        if radius <= 0:
            raise ValueError("Radius must be positive")

        self.radius = radius
        self.secret = secret
        logger.debug(f"All conditions were met. Sphere with radius {self.radius} was created.")
        logger.info(f"just for testing secret word secret={self.secret}")

    def volume(self):
        logger.info(f"For volume calculation, it was used formula (4/3) * math.pi * radius**3 ")
        return (4/3) * math.pi * self.radius**3

    def __repr__(self):
        return f"Sphere(radius={self.radius})"


class Cube:
    def __init__(self, side_length):
        self.side_length = side_length

    def volume(self):
        return self.side_length**3

    def __repr__(self):
        return f"Cube(side_length={self.side_length})"

class Cylinder:
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def volume(self):
        return 3.14 * self.radius**2 * self.height

    def __repr__(self):
        return f"Cylinder(radius={self.radius}, height={self.height})"

def calculate_volume_and_log_old(obj, logger_old=None):
    volume = obj.volume()
    if logger_old:
        logger_old.log_old(f'Object: {obj}, volume is: {volume}')
    return volume

def calculate_volume_and_log(obj, logger=None):
    volume = obj.volume()
    if logger:
        logger.info(f'Object: {obj}, volume is: {volume}')
    return volume

logger_old = SimpleLogger()

sphere_1 = Sphere(radius=2, secret="something")
cube = Cube(side_length=3)
# calculate_volume_and_log_old(sphere_1, logger_old)
calculate_volume_and_log(sphere_1, logger)
cube_1 = Cube(side_length=3)
# calculate_volume_and_log_old(cube_1, logger_old)
cylinder_1 = Cylinder(radius=2, height=3)
# calculate_volume_and_log_old(cylinder_1, logger_old)
