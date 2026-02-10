import time
from camera import capture_image, send_image_to_server
from distance_sensor import get_distance
from DoorState import DoorState

print('Calibrating fridge (door CLOSED)...')
time.sleep(3)

closed_distance = get_distance()
THRESHOLD = closed_distance + 0.15  # meters

print(f'Closed distance: {closed_distance:.2f} m')
print(f'Trigger threshold: {THRESHOLD:.2f} m')
print('System armed. Waiting for door open...')

door_state = DoorState.CLOSED

while True:
    distance = get_distance()

    if (door_state == DoorState.CLOSED) and (distance > THRESHOLD):
        door_state = DoorState.OPEN

        filename = capture_image()
        print(f'Door opened → photo taken: {filename}')
        send_image_to_server(filename)

    if (door_state == DoorState.OPEN) and (distance <= closed_distance + 0.05):
        door_state = DoorState.CLOSED
        print('Door closed again.')

    time.sleep(1)
