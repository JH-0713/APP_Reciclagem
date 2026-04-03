import flet as ft
import flet_camera as fc
from oauthlib.uri_validate import host


def main(page: ft.Page):
    page.title = "Selecionar Câmera"

    camera = fc.Camera(
        expand=True,
        preview_enabled=True
    )

    def usar_frontal(e):
        camera.constraints = {"video": {"facingMode": "user"}}
        page.update()

    def usar_traseira(e):
        camera.constraints = {"video": {"facingMode": "environment"}}
        page.update()

    page.add(
        ft.Column([
            ft.Row([
                ft.ElevatedButton("Frontal", on_click=usar_frontal),
                ft.ElevatedButton("Traseira", on_click=usar_traseira),
            ]),
            camera
        ])
    )

ft.app(target=main, view="web_browser", port=8550, host='0.0.0.0')