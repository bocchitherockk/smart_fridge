import time
from picamera2 import Picamera2
import requests
import os


UPLOAD_FOLDER = './upload'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

camera = Picamera2()
camera.configure(camera.create_still_configuration())
camera.start()

image_number = 0
def capture_image() -> None:
    global image_number
    filename = f'{UPLOAD_FOLDER}/image_{image_number}.jpg'
    camera.capture_file(filename)
    image_number += 1
    return filename

def send_image_to_server(image_path: str):
    server_ip_address = '192.168.100.57'
    server_port = '5000'
    upload_endpoint = '/upload'

    url = f'http://{server_ip_address}:{server_port}{upload_endpoint}'

    with open(image_path, 'rb') as img_file:
        files = {'image': img_file}
        response = requests.post(url, files=files)

