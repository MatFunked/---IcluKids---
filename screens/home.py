"""Menú principal: el pueblito de EducaInclu Kids."""

from __future__ import annotations

from typing import Any, Callable, Dict

import flet as ft

from utils.constants import (
    COLOR_ACIERTO,
    COLOR_ALERTA,
    COLOR_BLANCO,
    COLOR_BORDE,
    COLOR_FONDO,
    COLOR_FONDO_SUAVE,
    COLOR_PRIMARIO,
    COLOR_PRIMARIO_SUAVE,
    COLOR_TEXTO,
    COLOR_TEXTO_SUAVE,
    SCREEN_COMMUNICATION,
    SCREEN_GAMES,
    SCREEN_MATH,
    SCREEN_PROFILES,
)


def _sombra(opacidad: float = 0.07) -> ft.BoxShadow:
    return ft.BoxShadow(
        blur_radius=18,
        spread_radius=0,
        color=ft.Colors.with_opacity(opacidad, COLOR_TEXTO),
        offset=ft.Offset(0, 6),
    )


def _estilo_boton(
    radio: int = 16,
    horizontal: int = 18,
    vertical: int = 12,
) -> ft.ButtonStyle:
    return ft.ButtonStyle(
        shape=ft.RoundedRectangleBorder(radius=radio),
        padding=ft.Padding.symmetric(
            horizontal=horizontal,
            vertical=vertical,
        ),
    )


def _chip_modo(modo: Dict[str, Any]) -> ft.Container:
    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Text(modo["emoji"], size=11),
                ft.Text(
                    modo["nombre_corto"],
                    size=10,
                    color=COLOR_TEXTO,
                    weight=ft.FontWeight.W_600,
                ),
            ],
            spacing=4,
            tight=True,
        ),
        bgcolor=COLOR_BLANCO,
        border=ft.Border.all(1, modo["color"]),
        border_radius=10,
        padding=ft.Padding.symmetric(horizontal=7, vertical=3),
    )


def _tarjeta_modulo(
    emoji: str,
    titulo: str,
    descripcion: str,
    color: str,
    color_suave: str,
    al_entrar: Callable[[], None],
) -> ft.Container:
    return ft.Container(
        col={"xs": 12, "sm": 6, "md": 4},
        height=214,
        bgcolor=COLOR_BLANCO,
        border_radius=24,
        padding=14,
        border=ft.Border.all(2, COLOR_BORDE),
        shadow=_sombra(0.05),
        content=ft.Column(
            controls=[
                ft.Container(
                    content=ft.Text(emoji, size=30),
                    width=58,
                    height=58,
                    bgcolor=color_suave,
                    border_radius=18,
                    alignment=ft.Alignment.CENTER,
                ),
                ft.Text(
                    titulo,
                    size=17,
                    color=COLOR_TEXTO,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    descripcion,
                    size=11,
                    color=COLOR_TEXTO_SUAVE,
                    max_lines=3,
                    overflow=ft.TextOverflow.ELLIPSIS,
                    expand=True,
                ),
                ft.Button(
                    "Explorar",
                    icon=ft.Icons.ARROW_FORWARD,
                    bgcolor=color,
                    color=COLOR_BLANCO,
                    height=40,
                    style=_estilo_boton(14, 12, 8),
                    on_click=lambda e: al_entrar(),
                ),
            ],
            spacing=8,
        ),
    )


def _sin_perfil(navigator) -> ft.Container:
    return ft.Container(
        expand=True,
        bgcolor=COLOR_FONDO,
        alignment=ft.Alignment.CENTER,
        padding=30,
        content=ft.Column(
            controls=[
                ft.Container(
                    content=ft.Text("🏡", size=56),
                    width=100,
                    height=100,
                    bgcolor="#FFF8E1",
                    border_radius=32,
                    alignment=ft.Alignment.CENTER,
                ),
                ft.Text(
                    "Primero elige tu perfil",
                    size=24,
                    color=COLOR_TEXTO,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Así el pueblito sabrá cómo acompañarte y qué apoyos "
                    "preparar para ti.",
                    size=13,
                    color=COLOR_TEXTO_SUAVE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Button(
                    "Elegir mi perfil",
                    icon=ft.Icons.PERSON,
                    bgcolor=COLOR_PRIMARIO,
                    color=COLOR_BLANCO,
                    height=52,
                    style=_estilo_boton(16, 18, 12),
                    on_click=lambda e: navigator.navigate(SCREEN_PROFILES),
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=14,
        ),
    )


def create_home(navigator, state) -> ft.Control:
    """Construye el pueblito con el perfil activo."""
    perfil = state.perfil_activo
    if perfil is None:
        return _sin_perfil(navigator)

    config = perfil.config

    encabezado = ft.Container(
        gradient=ft.LinearGradient(
            colors=["#FFF3D6", "#EAF7FF"],
            begin=ft.Alignment.TOP_LEFT,
            end=ft.Alignment.BOTTOM_RIGHT,
        ),
        padding=ft.Padding.only(left=22, right=22, top=18, bottom=22),
        border_radius=ft.BorderRadius.only(
            bottom_left=32,
            bottom_right=32,
        ),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text(perfil.avatar, size=34),
                            width=64,
                            height=64,
                            bgcolor=COLOR_BLANCO,
                            border=ft.Border.all(2, config["color"]),
                            border_radius=22,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Column(
                            controls=[
                                ft.Text(
                                    f"¡Hola, {perfil.nombre}!",
                                    size=25,
                                    color=COLOR_TEXTO,
                                    weight=ft.FontWeight.BOLD,
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                ft.Text(
                                    perfil.resumen,
                                    size=12,
                                    color=COLOR_TEXTO_SUAVE,
                                ),
                            ],
                            spacing=0,
                            expand=True,
                        ),
                        ft.Button(
                            "Cambiar perfil",
                            icon=ft.Icons.SWAP_HORIZ,
                            bgcolor=COLOR_BLANCO,
                            color=COLOR_PRIMARIO,
                            height=42,
                            style=_estilo_boton(14, 12, 8),
                            on_click=lambda e: navigator.navigate(
                                SCREEN_PROFILES
                            ),
                        ),
                    ],
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(
                    bgcolor=config["color_suave"],
                    border=ft.Border.all(2, config["color"]),
                    border_radius=18,
                    padding=12,
                    content=ft.Row(
                        controls=[
                            ft.Text(config["emoji"], size=24),
                            ft.Column(
                                controls=[
                                    ft.Text(
                                        "Tu aventura de hoy",
                                        size=10,
                                        color=COLOR_TEXTO_SUAVE,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Text(
                                        state.resumen_accesibilidad,
                                        size=13,
                                        color=COLOR_TEXTO,
                                        weight=ft.FontWeight.BOLD,
                                        max_lines=2,
                                    ),
                                ],
                                spacing=1,
                                expand=True,
                            ),
                            ft.Container(
                                content=ft.Text(
                                    f"⭐ {state.points}",
                                    size=12,
                                    color=COLOR_ACIERTO,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                bgcolor=COLOR_BLANCO,
                                border_radius=10,
                                padding=ft.Padding.symmetric(
                                    horizontal=8,
                                    vertical=4,
                                ),
                            ),
                        ],
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
                ft.Row(
                    controls=[_chip_modo(modo) for modo in perfil.modos],
                    wrap=True,
                    spacing=5,
                    run_spacing=5,
                ),
            ],
            spacing=10,
        ),
    )

    modulos = ft.ResponsiveRow(
        controls=[
            _tarjeta_modulo(
                "🧮",
                "Matemáticas",
                "Cuenta, suma y descubre con Simón el Monito.",
                "#7FB7F8",
                "#EAF4FF",
                lambda: navigator.navigate(SCREEN_MATH),
            ),
            _tarjeta_modulo(
                "💬",
                "Comunicación",
                "Expresa lo que sientes con pictogramas, señas y voz.",
                "#C9A7F5",
                "#F4EDFF",
                lambda: navigator.navigate(SCREEN_COMMUNICATION),
            ),
            _tarjeta_modulo(
                "🎮",
                "Juegos",
                "Aprende jugando a tu ritmo, sin prisa y con alegría.",
                "#FFB05C",
                "#FFF1DE",
                lambda: navigator.navigate(SCREEN_GAMES),
            ),
        ],
        spacing=12,
        run_spacing=12,
    )

    cuerpo = ft.Container(
        padding=ft.Padding.only(left=18, right=18, top=18, bottom=26),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Column(
                            controls=[
                                ft.Text(
                                    "¿Qué quieres explorar hoy?",
                                    size=20,
                                    color=COLOR_TEXTO,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Text(
                                    "Elige una casita del pueblito.",
                                    size=12,
                                    color=COLOR_TEXTO_SUAVE,
                                ),
                            ],
                            spacing=1,
                            expand=True,
                        ),
                        ft.Container(
                            content=ft.Text(
                                "☀️ ☁️ 🏡 🌳",
                                size=18,
                            ),
                            bgcolor=COLOR_BLANCO,
                            border_radius=12,
                            padding=ft.Padding.symmetric(
                                horizontal=10,
                                vertical=4,
                            ),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                modulos,
                ft.Container(
                    bgcolor=COLOR_FONDO_SUAVE,
                    border_radius=16,
                    padding=12,
                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.FAVORITE,
                                color=COLOR_ALERTA,
                                size=18,
                            ),
                            ft.Text(
                                "Hecho con cariño para que cada niño brille "
                                "a su manera.",
                                size=11,
                                color=COLOR_TEXTO_SUAVE,
                                expand=True,
                            ),
                        ],
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
            ],
            spacing=14,
        ),
    )

    return ft.Container(
        expand=True,
        bgcolor=COLOR_FONDO,
        content=ft.Column(
            controls=[encabezado, cuerpo],
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        ),
    )
