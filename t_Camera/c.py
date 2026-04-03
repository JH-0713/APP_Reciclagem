import flet as ft
import cv2
import threading
from PIL import Image
import io
import base64

def camera_component(page: ft.Page):
    """
    Exibe o vídeo da câmera dentro do Flet usando ft.Image.
    Permite tirar foto e exibir abaixo do botão.
    """

    # Frame atual da câmera
    current_frame = {"frame": None}

    # Imagem do vídeo ao vivo
    live_image = ft.Image(src="", width=320, height=240)
    page.add(live_image)

    # Imagem da foto capturada
    photo_image = ft.Image(src="", width=320, height=240)
    page.add(photo_image)

    # Função para rodar a câmera
    def update_camera():
        cap = cv2.VideoCapture(1)  # segunda câmera
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

        while True:
            ret, frame = cap.read()
            if not ret:
                continue
            current_frame["frame"] = frame.copy()

            # Converter BGR para RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=50)  # JPEG mais rápido
            img_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")

            # Atualizar ft.Image
            live_image.src = f"data:image/jpeg;base64,{img_base64}"
            page.update()

    # Botão para tirar foto
    def take_photo(e):
        frame = current_frame["frame"]
        if frame is None:
            return
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=90)
        img_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")
        photo_image.src = f"data:image/jpeg;base64,{img_base64}"
        page.update()

    button = ft.ElevatedButton("Tirar Foto", on_click=take_photo)

    # Layout vertical: vídeo em cima, botão no meio, foto abaixo
    page.add(
        ft.Column(
            controls=[
                live_image,
                button,
            ],
            spacing=10
        )
    )

    # Rodar captura da câmera em thread separada
    threading.Thread(target=update_camera, daemon=True).start()


# Função principal Flet Desktop
def main(page: ft.Page):
    page.title = "Câmera Integrada no Flet"
    camera_component(page)


ft.app(target=main)