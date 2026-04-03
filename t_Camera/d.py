import flet as ft
import cv2
import threading

def main(page: ft.Page):
    page.title = "Câmera Desktop (Flet + OpenCV)"

    cap = {"cam": None}

    # Iniciar câmera
    def start_camera(e):
        if cap["cam"] is not None:
            return

        cap["cam"] = cv2.VideoCapture(0)

        def run():
            while True:
                ret, frame = cap["cam"].read()
                if not ret:
                    break

                cv2.imshow("Camera (Pressione Q para fechar)", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

            cap["cam"].release()
            cap["cam"] = None
            cv2.destroyAllWindows()

        threading.Thread(target=run, daemon=True).start()

    # Parar câmera
    def stop_camera(e):
        if cap["cam"] is not None:
            cap["cam"].release()
            cap["cam"] = None
            cv2.destroyAllWindows()

    page.add(
        ft.Column([
            ft.Text("Controle da Câmera (Desktop)"),
            ft.ElevatedButton("Abrir Câmera", on_click=start_camera),
            ft.ElevatedButton("Fechar Câmera", on_click=stop_camera),
        ])
    )

ft.app(target=main)