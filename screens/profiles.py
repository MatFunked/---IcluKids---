"""Pantalla de selección y creación de perfiles.

La pantalla está pensada para niños de 6 a 8 años: textos cortos, botones
grandes, colores suaves y una tarjeta por cada forma de aprender. Al elegir un
perfil se guarda en ``AppState`` y se entra al menú principal (el pueblito).
"""

from __future__ import annotations

from typing import Any, Dict

import flet as ft

from models.app_state import (
    CONFIGURACION_DISCAPACIDADES,
    MODOS_ACCESIBILIDAD,
)
from utils.constants import (
    AVATARES_DISPONIBLES,
    COLOR_ACIERTO,
    COLOR_ALERTA,
    COLOR_ALERTA_SUAVE,
    COLOR_ALERTA_TEXTO,
    COLOR_AMARILLO_SUAVE,
    COLOR_BLANCO,
    COLOR_BORDE,
    COLOR_FONDO,
    COLOR_FONDO_SUAVE,
    COLOR_PRIMARIO,
    COLOR_PRIMARIO_SUAVE,
    COLOR_TEXTO,
    COLOR_TEXTO_SUAVE,
    EDADES_DISPONIBLES,
    SCREEN_HOME,
)


# =========================================================
# AYUDAS VISUALES
# =========================================================

def _sombra(opacidad: float = 0.08) -> ft.BoxShadow:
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


def _estilo_avatar(seleccionado: bool) -> ft.ButtonStyle:
    return ft.ButtonStyle(
        padding=ft.Padding.all(0),
        shape=ft.RoundedRectangleBorder(radius=28),
        bgcolor=COLOR_PRIMARIO_SUAVE if seleccionado else COLOR_BLANCO,
        side=ft.BorderSide(
            3 if seleccionado else 2,
            COLOR_PRIMARIO if seleccionado else COLOR_BORDE,
        ),
    )


def _estilo_edad(seleccionado: bool) -> ft.ButtonStyle:
    return ft.ButtonStyle(
        padding=ft.Padding.symmetric(horizontal=10, vertical=8),
        shape=ft.RoundedRectangleBorder(radius=20),
        bgcolor=COLOR_PRIMARIO_SUAVE if seleccionado else COLOR_BLANCO,
        side=ft.BorderSide(
            3 if seleccionado else 2,
            COLOR_PRIMARIO if seleccionado else COLOR_BORDE,
        ),
    )


def _estilo_condicion(clave: str, seleccionado: bool) -> ft.ButtonStyle:
    config = CONFIGURACION_DISCAPACIDADES[clave]
    return ft.ButtonStyle(
        padding=ft.Padding.all(11),
        shape=ft.RoundedRectangleBorder(radius=22),
        bgcolor=config["color_suave"] if seleccionado else COLOR_BLANCO,
        side=ft.BorderSide(
            3 if seleccionado else 2,
            config["color"] if seleccionado else COLOR_BORDE,
        ),
        alignment=ft.Alignment.CENTER_LEFT,
        overlay_color=ft.Colors.with_opacity(0.08, config["color"]),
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
        bgcolor=modo.get("color_suave", COLOR_FONDO_SUAVE),
        border_radius=10,
        padding=ft.Padding.symmetric(horizontal=7, vertical=3),
    )


def _chip_apoyo(texto: str, color: str) -> ft.Container:
    return ft.Container(
        content=ft.Text(
            texto,
            size=10,
            color=COLOR_TEXTO,
            weight=ft.FontWeight.W_500,
        ),
        bgcolor=COLOR_BLANCO,
        border=ft.Border.all(1, color),
        border_radius=10,
        padding=ft.Padding.symmetric(horizontal=7, vertical=3),
    )


def _seccion(
    numero: int,
    titulo: str,
    subtitulo: str,
    contenido: ft.Control,
) -> ft.Container:
    return ft.Container(
        bgcolor=COLOR_BLANCO,
        border_radius=24,
        padding=15,
        border=ft.Border.all(2, COLOR_BORDE),
        shadow=_sombra(0.04),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text(
                                str(numero),
                                size=13,
                                color=COLOR_BLANCO,
                                weight=ft.FontWeight.BOLD,
                            ),
                            width=30,
                            height=30,
                            bgcolor=COLOR_PRIMARIO,
                            border_radius=10,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Column(
                            controls=[
                                ft.Text(
                                    titulo,
                                    size=17,
                                    color=COLOR_TEXTO,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Text(
                                    subtitulo,
                                    size=11,
                                    color=COLOR_TEXTO_SUAVE,
                                    max_lines=2,
                                ),
                            ],
                            spacing=1,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                ),
                contenido,
            ],
            spacing=12,
        ),
    )


def _encabezado() -> ft.Container:
    return ft.Container(
        gradient=ft.LinearGradient(
            colors=["#6F5BE8", "#7FB7F8", "#A8E6CF"],
            begin=ft.Alignment.TOP_LEFT,
            end=ft.Alignment.BOTTOM_RIGHT,
        ),
        padding=ft.Padding.only(left=22, right=22, top=18, bottom=24),
        border_radius=ft.BorderRadius.only(
            bottom_left=34,
            bottom_right=34,
        ),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text("🎒", size=26),
                            width=52,
                            height=52,
                            bgcolor=ft.Colors.with_opacity(0.22, COLOR_BLANCO),
                            border_radius=18,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Column(
                            controls=[
                                ft.Text(
                                    "EducaInclu Kids",
                                    size=20,
                                    color=COLOR_BLANCO,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Text(
                                    "Un pueblito hecho para ti",
                                    size=12,
                                    color="#F4F0FF",
                                ),
                            ],
                            spacing=0,
                            expand=True,
                        ),
                        ft.Container(
                            content=ft.Text("🌈", size=24),
                            width=42,
                            height=42,
                            bgcolor=ft.Colors.with_opacity(0.18, COLOR_BLANCO),
                            border_radius=14,
                            alignment=ft.Alignment.CENTER,
                        ),
                    ],
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Text(
                    "¿Quién va a jugar hoy?",
                    size=28,
                    color=COLOR_BLANCO,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Elige tu perfil o crea uno nuevo. Cada niño aprende a su "
                    "ritmo y con los apoyos que necesita.",
                    size=13,
                    color="#F4F0FF",
                    max_lines=3,
                ),
            ],
            spacing=8,
        ),
    )


def _nota_inclusion() -> ft.Container:
    return ft.Container(
        bgcolor=COLOR_ALERTA_SUAVE,
        border_radius=16,
        padding=12,
        content=ft.Row(
            controls=[
                ft.Icon(ft.Icons.FAVORITE, color=COLOR_ALERTA, size=18),
                ft.Text(
                    "Aquí no hay una forma correcta de aprender. Elige los "
                    "apoyos que te hagan sentir cómodo.",
                    size=11,
                    color=COLOR_TEXTO_SUAVE,
                    expand=True,
                ),
            ],
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


# =========================================================
# PANTALLA
# =========================================================

def create_profiles(navigator, state) -> ft.Container:
    """Construye la pantalla de perfiles para el navegador de la app."""
    page = navigator.page
    cuerpo = ft.Container(expand=True)

    # Datos temporales del formulario. No se guardan hasta pulsar el botón
    # final, así el estado global solo recibe perfiles completos.
    formulario: Dict[str, Any] = {
        "nombre": "",
        "edad": EDADES_DISPONIBLES[0],
        "discapacidad": None,
        "avatar": AVATARES_DISPONIBLES[0],
    }

    # Referencias a controles que cambian durante la edición.
    ui: Dict[str, Any] = {}

    # -------------------------
    # Acciones
    # -------------------------

    def elegir_perfil(perfil) -> None:
        state.seleccionar_perfil(perfil)
        navigator.navigate(SCREEN_HOME)

    def mostrar_lista() -> None:
        if state.tiene_perfiles:
            tarjetas = [
                _tarjeta_perfil(perfil, state, elegir_perfil)
                for perfil in state.perfiles
            ]
            cuerpo.content = ft.Container(
                padding=ft.Padding.only(
                    left=18,
                    right=18,
                    top=20,
                    bottom=26,
                ),
                content=ft.Column(
                    controls=[
                        ft.Row(
                            controls=[
                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "Los perfiles del pueblito",
                                            size=20,
                                            color=COLOR_TEXTO,
                                            weight=ft.FontWeight.BOLD,
                                        ),
                                        ft.Text(
                                            "Toca un perfil para entrar o "
                                            "crea uno nuevo.",
                                            size=12,
                                            color=COLOR_TEXTO_SUAVE,
                                        ),
                                    ],
                                    spacing=1,
                                    expand=True,
                                ),
                                ft.Container(
                                    content=ft.Text(
                                        f"🏡 {len(state.perfiles)}",
                                        size=12,
                                        color=COLOR_PRIMARIO,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    bgcolor=COLOR_PRIMARIO_SUAVE,
                                    border_radius=12,
                                    padding=ft.Padding.symmetric(
                                        horizontal=10,
                                        vertical=6,
                                    ),
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.ResponsiveRow(
                            controls=tarjetas,
                            spacing=12,
                            run_spacing=12,
                        ),
                        ft.Button(
                            "＋ Crear un nuevo perfil",
                            icon=ft.Icons.ADD,
                            bgcolor=COLOR_PRIMARIO,
                            color=COLOR_BLANCO,
                            height=52,
                            style=_estilo_boton(16, 18, 12),
                            on_click=lambda e: ir_a_crear(),
                        ),
                        _nota_inclusion(),
                    ],
                    spacing=14,
                ),
            )
        else:
            cuerpo.content = _estado_vacio()

    def volver_al_listado(e=None) -> None:
        mostrar_lista()
        page.update()

    def _construir_formulario() -> ft.Container:
        nombre_field = ft.TextField(
            label="Tu nombre",
            hint_text="Escribe tu nombre aquí",
            value=formulario["nombre"],
            max_length=18,
            autofocus=True,
            text_size=18,
            filled=True,
            fill_color="#FAF8FF",
            border=ft.OutlineInputBorder(
                side=ft.BorderSide(2, COLOR_BORDE),
                border_radius=18,
            ),
            prefix_icon=ft.Icons.EMOJI_EMOTIONS,
        )
        ui["nombre"] = nombre_field

        error_container = ft.Container(
            visible=False,
            bgcolor=COLOR_ALERTA_SUAVE,
            border_radius=16,
            padding=12,
        )
        ui["error"] = error_container

        vista_previa = ft.Container(
            bgcolor=COLOR_FONDO_SUAVE,
            border=ft.Border.all(2, COLOR_BORDE),
            border_radius=18,
            padding=12,
        )
        ui["preview"] = vista_previa

        def mostrar_error(mensaje: str) -> None:
            error_container.content = ft.Row(
                controls=[
                    ft.Icon(
                        ft.Icons.WARNING_AMBER_ROUNDED,
                        color=COLOR_ALERTA,
                        size=20,
                    ),
                    ft.Text(
                        mensaje,
                        size=12,
                        color=COLOR_ALERTA_TEXTO,
                        weight=ft.FontWeight.W_600,
                        expand=True,
                    ),
                ],
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            )
            error_container.visible = True
            page.update()

        def ocultar_error() -> None:
            error_container.visible = False

        def al_cambiar_nombre(e=None) -> None:
            if nombre_field.error:
                nombre_field.error = None
                page.update()

        nombre_field.on_change = al_cambiar_nombre

        def actualizar_vista_previa(actualizar: bool = True) -> None:
            clave = formulario["discapacidad"]
            if clave is None:
                vista_previa.bgcolor = COLOR_FONDO_SUAVE
                vista_previa.border = ft.Border.all(2, COLOR_BORDE)
                vista_previa.content = ft.Row(
                    controls=[
                        ft.Text("💡", size=20),
                        ft.Text(
                            "Elige una opción para ver los apoyos que te "
                            "acompañarán en el pueblito.",
                            size=11,
                            color=COLOR_TEXTO_SUAVE,
                            expand=True,
                        ),
                    ],
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                )
            else:
                config = CONFIGURACION_DISCAPACIDADES[clave]
                modos = [
                    MODOS_ACCESIBILIDAD[modo_id]
                    for modo_id in config["modos"]
                ]
                vista_previa.bgcolor = config["color_suave"]
                vista_previa.border = ft.Border.all(2, config["color"])
                vista_previa.content = ft.Column(
                    controls=[
                        ft.Row(
                            controls=[
                                ft.Container(
                                    content=ft.Text(
                                        config["emoji"],
                                        size=24,
                                    ),
                                    width=42,
                                    height=42,
                                    bgcolor=COLOR_BLANCO,
                                    border_radius=14,
                                    alignment=ft.Alignment.CENTER,
                                ),
                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "Así te acompañaremos",
                                            size=14,
                                            color=COLOR_TEXTO,
                                            weight=ft.FontWeight.BOLD,
                                        ),
                                        ft.Text(
                                            config["descripcion"],
                                            size=11,
                                            color=COLOR_TEXTO_SUAVE,
                                            max_lines=3,
                                        ),
                                    ],
                                    spacing=1,
                                    expand=True,
                                ),
                            ],
                            spacing=9,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.Row(
                            controls=[_chip_modo(modo) for modo in modos],
                            wrap=True,
                            spacing=5,
                            run_spacing=5,
                        ),
                        ft.Row(
                            controls=[
                                _chip_apoyo(apoyo, config["color"])
                                for apoyo in config["apoyos"]
                            ],
                            wrap=True,
                            spacing=5,
                            run_spacing=5,
                        ),
                        ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.Icons.LIGHTBULB,
                                    color=config["color"],
                                    size=16,
                                ),
                                ft.Text(
                                    config["consejo"],
                                    size=10,
                                    color=COLOR_TEXTO_SUAVE,
                                    expand=True,
                                ),
                            ],
                            spacing=6,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                    ],
                    spacing=8,
                )

            if actualizar:
                page.update()

        # -------------------------
        # Avatar
        # -------------------------

        avatar_row = ft.Row(
            controls=[],
            wrap=True,
            spacing=8,
            run_spacing=8,
            alignment=ft.MainAxisAlignment.CENTER,
        )
        avatar_buttons: Dict[str, ft.Button] = {}

        def elegir_avatar(avatar: str) -> None:
            formulario["avatar"] = avatar
            for valor, boton in avatar_buttons.items():
                boton.style = _estilo_avatar(valor == avatar)
            page.update()

        for avatar in AVATARES_DISPONIBLES:
            boton = ft.Button(
                content=ft.Text(avatar, size=26),
                width=54,
                height=54,
                tooltip="Elegir este avatar",
                style=_estilo_avatar(avatar == formulario["avatar"]),
                on_click=lambda e, a=avatar: elegir_avatar(a),
            )
            avatar_buttons[avatar] = boton
            avatar_row.controls.append(boton)

        # -------------------------
        # Edad
        # -------------------------

        emojis_edad = {6: "🌱", 7: "🌿", 8: "🌳"}
        edad_row = ft.Row(
            controls=[],
            wrap=True,
            spacing=10,
            run_spacing=10,
            alignment=ft.MainAxisAlignment.CENTER,
        )
        edad_buttons: Dict[int, ft.Button] = {}

        def elegir_edad(edad: int) -> None:
            formulario["edad"] = edad
            for valor, boton in edad_buttons.items():
                boton.style = _estilo_edad(valor == edad)
            page.update()

        for edad in EDADES_DISPONIBLES:
            boton = ft.Button(
                content=ft.Column(
                    controls=[
                        ft.Text(emojis_edad[edad], size=24),
                        ft.Text(
                            f"{edad} años",
                            size=14,
                            color=COLOR_TEXTO,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    spacing=0,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    tight=True,
                ),
                width=98,
                height=82,
                tooltip=f"Elegir {edad} años",
                style=_estilo_edad(edad == formulario["edad"]),
                on_click=lambda e, x=edad: elegir_edad(x),
            )
            edad_buttons[edad] = boton
            edad_row.controls.append(boton)

        # -------------------------
        # Condición / discapacidad
        # -------------------------

        condicion_row = ft.ResponsiveRow(
            controls=[],
            spacing=10,
            run_spacing=10,
        )
        condicion_buttons: Dict[str, ft.Button] = {}
        condicion_checks: Dict[str, ft.Icon] = {}

        def elegir_discapacidad(clave: str) -> None:
            formulario["discapacidad"] = clave
            for key, boton in condicion_buttons.items():
                boton.style = _estilo_condicion(key, key == clave)
                check = condicion_checks[key]
                check.icon = (
                    ft.Icons.CHECK_CIRCLE
                    if key == clave
                    else ft.Icons.RADIO_BUTTON_UNCHECKED
                )
                check.color = (
                    CONFIGURACION_DISCAPACIDADES[key]["color"]
                    if key == clave
                    else COLOR_BORDE
                )
            ocultar_error()
            actualizar_vista_previa(actualizar=False)
            page.update()

        for clave, config in CONFIGURACION_DISCAPACIDADES.items():
            check = ft.Icon(
                ft.Icons.RADIO_BUTTON_UNCHECKED,
                color=COLOR_BORDE,
                size=22,
            )
            condicion_checks[clave] = check

            boton = ft.Button(
                content=ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text(config["emoji"], size=26),
                            width=48,
                            height=48,
                            bgcolor=config["color_suave"],
                            border_radius=16,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Column(
                            controls=[
                                ft.Text(
                                    config["nombre"],
                                    size=13,
                                    color=COLOR_TEXTO,
                                    weight=ft.FontWeight.BOLD,
                                    max_lines=2,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                ft.Text(
                                    config["descripcion_corta"],
                                    size=10,
                                    color=COLOR_TEXTO_SUAVE,
                                    max_lines=2,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                ft.Row(
                                    controls=[
                                        _chip_modo(
                                            MODOS_ACCESIBILIDAD[modo_id]
                                        )
                                        for modo_id in config["modos"]
                                    ],
                                    wrap=True,
                                    spacing=4,
                                    run_spacing=4,
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                        check,
                    ],
                    spacing=9,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                col={"xs": 12, "md": 6},
                height=132,
                tooltip=f"Elegir {config['nombre']}",
                style=_estilo_condicion(
                    clave,
                    clave == formulario["discapacidad"],
                ),
                on_click=lambda e, k=clave: elegir_discapacidad(k),
            )
            condicion_buttons[clave] = boton
            condicion_row.controls.append(boton)

        # -------------------------
        # Guardar
        # -------------------------

        def guardar_perfil(e=None) -> None:
            nombre = (nombre_field.value or "").strip()
            if not nombre:
                nombre_field.error = "Escribe tu nombre para empezar."
                mostrar_error(
                    "Necesitamos un nombre para personalizar tu aventura."
                )
                return

            nombre_field.error = None
            if formulario["discapacidad"] is None:
                mostrar_error(
                    "Elige cómo te gusta aprender para preparar tus apoyos."
                )
                return

            try:
                perfil = state.crear_perfil(
                    nombre=nombre,
                    edad=formulario["edad"],
                    discapacidad=formulario["discapacidad"],
                    avatar=formulario["avatar"],
                )
            except ValueError as error:
                mostrar_error(str(error))
                return

            state.seleccionar_perfil(perfil)
            navigator.navigate(SCREEN_HOME)

        actualizar_vista_previa(actualizar=False)

        return ft.Container(
            padding=ft.Padding.only(left=18, right=18, top=12, bottom=26),
            content=ft.Column(
                controls=[
                    ft.TextButton(
                        "Volver a los perfiles",
                        icon=ft.Icons.ARROW_BACK,
                        on_click=lambda e: volver_al_listado(),
                    ),
                    ft.Text(
                        "Crea tu perfil de aventura",
                        size=24,
                        color=COLOR_TEXTO,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        "Solo necesitamos tres cosas para preparar el "
                        "pueblito a tu medida.",
                        size=12,
                        color=COLOR_TEXTO_SUAVE,
                    ),
                    _seccion(
                        1,
                        "Tu nombre",
                        "Así te llamaremos en el pueblito.",
                        nombre_field,
                    ),
                    _seccion(
                        2,
                        "Tu avatar",
                        "Elige el animal que te acompañará.",
                        avatar_row,
                    ),
                    _seccion(
                        3,
                        "Tu edad",
                        "Elige cuántos años tienes.",
                        edad_row,
                    ),
                    _seccion(
                        4,
                        "¿Cómo te gusta aprender?",
                        "Elige la opción que mejor te describa. No hay "
                        "respuestas incorrectas.",
                        ft.Column(
                            controls=[condicion_row, vista_previa],
                            spacing=12,
                        ),
                    ),
                    error_container,
                    ft.Button(
                        "¡Crear mi perfil y entrar!",
                        icon=ft.Icons.CELEBRATION,
                        bgcolor=COLOR_ACIERTO,
                        color=COLOR_BLANCO,
                        height=56,
                        style=_estilo_boton(18, 20, 14),
                        on_click=guardar_perfil,
                    ),
                    ft.Text(
                        "Podrás cambiar de perfil cuando quieras.",
                        size=11,
                        color=COLOR_TEXTO_SUAVE,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    _nota_inclusion(),
                ],
                spacing=12,
            ),
        )

    def mostrar_formulario() -> None:
        formulario.update(
            nombre="",
            edad=EDADES_DISPONIBLES[0],
            discapacidad=None,
            avatar=AVATARES_DISPONIBLES[0],
        )
        cuerpo.content = _construir_formulario()

    def ir_a_crear(e=None) -> None:
        mostrar_formulario()
        page.update()

    def _estado_vacio() -> ft.Container:
        return ft.Container(
            padding=ft.Padding.only(left=18, right=18, top=22, bottom=26),
            content=ft.Container(
                bgcolor=COLOR_BLANCO,
                border_radius=30,
                padding=ft.Padding.all(26),
                border=ft.Border.all(2, COLOR_BORDE),
                shadow=_sombra(0.05),
                content=ft.Column(
                    controls=[
                        ft.Container(
                            content=ft.Text("🏡", size=56),
                            width=100,
                            height=100,
                            bgcolor=COLOR_AMARILLO_SUAVE,
                            border_radius=32,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Text(
                            "El pueblito está esperando por ti",
                            size=21,
                            color=COLOR_TEXTO,
                            weight=ft.FontWeight.BOLD,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Text(
                            "Crea el primer perfil para empezar la aventura. "
                            "Solo necesitas un nombre, tu edad y cómo te "
                            "gusta aprender.",
                            size=13,
                            color=COLOR_TEXTO_SUAVE,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Button(
                            "Crear mi perfil",
                            icon=ft.Icons.ADD,
                            bgcolor=COLOR_PRIMARIO,
                            color=COLOR_BLANCO,
                            height=52,
                            style=_estilo_boton(16, 18, 12),
                            on_click=lambda e: ir_a_crear(),
                        ),
                        _nota_inclusion(),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=14,
                ),
            ),
        )

    mostrar_lista()

    return ft.Container(
        expand=True,
        bgcolor=COLOR_FONDO,
        content=ft.Column(
            controls=[_encabezado(), cuerpo],
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        ),
    )


def _tarjeta_perfil(perfil, state, al_entrar) -> ft.Container:
    """Tarjeta de un perfil ya creado."""
    config = perfil.config
    activo = (
        state.perfil_activo is not None
        and state.perfil_activo.id == perfil.id
    )

    return ft.Container(
        col={"xs": 12, "sm": 6},
        bgcolor=COLOR_BLANCO,
        border_radius=26,
        padding=14,
        border=ft.Border.all(
            3 if activo else 2,
            config["color"] if activo else COLOR_BORDE,
        ),
        shadow=_sombra(0.06),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text(perfil.avatar, size=32),
                            width=62,
                            height=62,
                            bgcolor=config["color_suave"],
                            border_radius=22,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Column(
                            controls=[
                                ft.Row(
                                    controls=[
                                        ft.Text(
                                            perfil.nombre,
                                            size=18,
                                            color=COLOR_TEXTO,
                                            weight=ft.FontWeight.BOLD,
                                            max_lines=1,
                                            overflow=ft.TextOverflow.ELLIPSIS,
                                        ),
                                        ft.Container(
                                            content=ft.Text(
                                                "En uso",
                                                size=9,
                                                color=COLOR_ACIERTO,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                            bgcolor="#E4F8EF",
                                            border_radius=8,
                                            padding=ft.Padding.symmetric(
                                                horizontal=6,
                                                vertical=2,
                                            ),
                                            visible=activo,
                                        ),
                                    ],
                                    spacing=6,
                                    wrap=True,
                                ),
                                ft.Text(
                                    perfil.resumen,
                                    size=11,
                                    color=COLOR_TEXTO_SUAVE,
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                        ft.Icon(
                            ft.Icons.CHECK_CIRCLE
                            if activo
                            else ft.Icons.CHEVRON_RIGHT,
                            color=config["color"] if activo else COLOR_TEXTO_SUAVE,
                            size=22,
                        ),
                    ],
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(
                    bgcolor=config["color_suave"],
                    border_radius=14,
                    padding=10,
                    content=ft.Text(
                        config["descripcion_corta"],
                        size=11,
                        color=COLOR_TEXTO,
                        max_lines=2,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                ),
                ft.Row(
                    controls=[_chip_modo(modo) for modo in perfil.modos],
                    wrap=True,
                    spacing=5,
                    run_spacing=5,
                ),
                ft.Button(
                    "¡Vamos a jugar!",
                    icon=ft.Icons.PLAY_ARROW,
                    bgcolor=config["color"],
                    color=COLOR_BLANCO,
                    height=42,
                    tooltip=(
                        f"Entrar al pueblito con el perfil de {perfil.nombre}"
                    ),
                    style=_estilo_boton(14, 12, 8),
                    on_click=lambda e, p=perfil: al_entrar(p),
                ),
            ],
            spacing=10,
        ),
    )
