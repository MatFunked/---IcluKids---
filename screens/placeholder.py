import flet as ft


def create_placeholder(title, navigator, state):
    return ft.Column(
        controls=[
            ft.Text(title, size=30, weight=ft.FontWeight.BOLD),
            ft.Text("Este módulo todavía está en desarrollo."),
            ft.Text(f"Puntos actuales: {state.points}"),
            ft.Button(
                "Volver al menú",
                on_click=lambda e: navigator.navigate("home"),
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,
    )