import asyncio

import flet as fl
from flet import ThemeMode, Text, TextField, OutlinedButton, Column, CrossAxisAlignment, Container, Colors, FontWeight, \
    ElevatedButton, FilledButton, FilledTonalButton, View
from flet.controls.border_radius import horizontal


def main(page: fl.Page):
    # configurações
    page.title = "APP"
    page.theme_mode = ThemeMode.LIGHT  # ThemeMode.LIGHT ou DARK
    page.window.width = 400
    page.window.height = 700

    # Funções

    # Navegar
    def navigation(route):
        asyncio.create_task(
            page.push_route(route)
        )

    # Gerenciar as telas(routes)

    def route_change():
        page.views.clear()
        page.views.append(
            View(
                route="/",
                controls=[
                    fl.AppBar(),
                    
                ],
            )

        )
        if page.route == "/ver_funcionario":
            page.views.append(
                View(
                    route="/ver_funcionario",
                    controls=[
                        fl.AppBar(
                        ),

                    ]
                )
            )

    # Voltar

    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]

    # Componentes

    # Eventos
        page.on_route_change = route_change
        page.on_view_pop = view_pop

        route_change()





ft.run(main)