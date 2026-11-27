import flet as ft

from models.app_state import obtener_estado_global
from components.navigation import Navigator

from screens.home import create_home
from screens.profiles import create_profiles
from screens.placeholder import create_placeholder

from utils.constants import (
    APP_TITLE,
    COLOR_FONDO,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    SCREEN_PROFILES,
    SCREEN_HOME,
    SCREEN_MATH,
    SCREEN_COMMUNICATION,
    SCREEN_GAMES,
)


def main(page: ft.Page):
    page.title = APP_TITLE
    page.window.width = WINDOW_WIDTH
    page.window.height = WINDOW_HEIGHT
    page.bgcolor = COLOR_FONDO
    page.padding = 0
    page.theme_mode = ft.ThemeMode.LIGHT

    state = obtener_estado_global()
    navigator = Navigator(page, state)

    # Registrar pantallas
    navigator.register(
        SCREEN_PROFILES,
        lambda nav, state: create_profiles(nav, state),
    )

    navigator.register(
        SCREEN_HOME,
        lambda nav, state: create_home(nav, state),
    )

    navigator.register(
        SCREEN_MATH,
        lambda nav, state: create_placeholder("Matemáticas", nav, state),
    )

    navigator.register(
        SCREEN_COMMUNICATION,
        lambda nav, state: create_placeholder("Comunicación", nav, state),
    )

    navigator.register(
        SCREEN_GAMES,
        lambda nav, state: create_placeholder("Juegos", nav, state),
    )

    # Si ya hay un perfil activo (por ejemplo, al recargar en caliente),
    # entramos directo al pueblito. Si no, empezamos eligiendo perfil.
    pantalla_inicial = (
        SCREEN_HOME if state.perfil_activo is not None else SCREEN_PROFILES
    )
    navigator.navigate(pantalla_inicial)


ft.run(main)
