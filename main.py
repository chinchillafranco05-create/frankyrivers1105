import flet as ft
from frontend.ui import crear_pagina


def main(page: ft.Page):
    page.title = "Tech Store"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#05070B"
    page.padding = 0
    page.spacing = 0

    page.add(
        ft.Container(
            content=crear_pagina(page),
            expand=True,
            bgcolor="#05070B",
        )
    )


if __name__ == "__main__":
    ft.run(
        main,
        view=ft.AppView.WEB_BROWSER,
        assets_dir="assets"
    )