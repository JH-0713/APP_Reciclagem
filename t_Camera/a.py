import flet as ft
import cv2
import threading
from PIL import Image
import io
import base64

def main(page: ft.Page):
    page.title = "Camera com Flet"

    # Pixel branco inicial para evitar erro
    blank_image = Image.new("RGB", (1, 1), color=(255, 255, 255))
    buf = io.BytesIO()
    blank_image.save(buf, format="JPEG")
    blank_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    camera_image = ft.Image(src=f"data:image/jpeg;base64,{blank_base64}", width=320, height=240)
    page.add(camera_image)

    def update_camera():
        cap = cv2.VideoCapture(0)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=50)
            camera_image.src = f"data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode('utf-8')}"
            page.update()

    threading.Thread(target=update_camera, daemon=True).start()

ft.app(target=main)