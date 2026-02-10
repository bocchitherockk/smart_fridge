from gpiozero import DistanceSensor
import time

# these are gpio pin numbers, not absolute physical pin numbers
TRIG = 23
ECHO = 24

distance_sensor = DistanceSensor(
    trigger=TRIG,
    echo=ECHO,
    # max_distance=1.0
)


def get_distance() -> float:
    return distance_sensor.distance
