"""Estado global y modelos de EducaInclu Kids.

Este módulo concentra dos piezas importantes:

* ``PerfilNino``: los datos de cada niño y la configuración de apoyos que
  necesita.
* ``AppState``: el estado que comparten todas las pantallas (perfil activo,
  modo de accesibilidad, puntos, etc.).

La idea es que las pantallas nunca guarden información propia del niño. Todo
se lee y se escribe aquí, de modo que el resto de módulos pueda adaptarse al
perfil activo sin repetir lógica.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import uuid4

from utils.constants import (
    DEFAULT_LANGUAGE,
    EDADES_DISPONIBLES,
    INITIAL_POINTS,
    SCREEN_PROFILES,
)


# =========================================================
# MODOS DE ACCESIBILIDAD
# =========================================================

MODOS_ACCESIBILIDAD: Dict[str, Dict[str, Any]] = {
    "mirada_magica": {
        "id": "mirada_magica",
        "nombre": "Mirada Mágica",
        "nombre_corto": "Mirada Mágica",
        "emoji": "👀",
        "descripcion": "Selecciona con la mirada o con un toque grande y pausado.",
        "color": "#7FB7F8",
        "color_suave": "#EAF4FF",
    },
    "explorador_auditivo": {
        "id": "explorador_auditivo",
        "nombre": "Explorador Auditivo",
        "nombre_corto": "Explorador Auditivo",
        "emoji": "🎧",
        "descripcion": "Todo se escucha y se puede elegir con un toque.",
        "color": "#A8E6CF",
        "color_suave": "#E9FBF3",
    },
    "mensajero_magico": {
        "id": "mensajero_magico",
        "nombre": "Mensajero Mágico",
        "nombre_corto": "Mensajero Mágico",
        "emoji": "💬",
        "descripcion": "Comunica lo que sientes con pictogramas y voz.",
        "color": "#C9A7F5",
        "color_suave": "#F4EDFF",
    },
    "aventura_visual": {
        "id": "aventura_visual",
        "nombre": "Aventura Visual y Señas",
        "nombre_corto": "Aventura Visual",
        "emoji": "🤟",
        "descripcion": "Aprende con imágenes, colores, texto grande y señas.",
        "color": "#FFD166",
        "color_suave": "#FFF8E1",
    },
    "modo_silencio": {
        "id": "modo_silencio",
        "nombre": "Modo Silencio Visual",
        "nombre_corto": "Silencio Visual",
        "emoji": "🤫",
        "descripcion": "Sin sonidos fuertes; todo se apoya con imágenes.",
        "color": "#FFB4A2",
        "color_suave": "#FFF0EC",
    },
    "ritmo_tranquilo": {
        "id": "ritmo_tranquilo",
        "nombre": "Ritmo Tranquilo",
        "nombre_corto": "Ritmo Tranquilo",
        "emoji": "🌿",
        "descripcion": "Sin cronómetros, con música suave, pausas y cuna.",
        "color": "#A8E6CF",
        "color_suave": "#E9FBF3",
    },
}


# =========================================================
# CONFIGURACIÓN DE LOS 5 PERFILES
# =========================================================

CONFIGURACION_DISCAPACIDADES: Dict[str, Dict[str, Any]] = {
    "motora": {
        "id": "motora",
        "nombre": "Movilidad reducida",
        "titulo": "Discapacidad motora",
        "emoji": "🦽",
        "color": "#7FB7F8",
        "color_boton": "#3B82D6",
        "color_suave": "#EAF4FF",
        "descripcion": (
            "Juega con movimientos grandes, mirada o voz, sin necesidad de "
            "usar el mouse con precisión."
        ),
        "descripcion_corta": (
            "Apoyos para jugar con la mirada, la voz o toques grandes."
        ),
        "modo_principal": "mirada_magica",
        "modos": ["mirada_magica", "explorador_auditivo"],
        "apoyos": [
            "Botones grandes",
            "Selección por mirada",
            "Navegación por voz",
            "Sin arrastrar",
        ],
        "consejo": (
            "Puedes elegir con un toque largo o con la mirada. No hay prisa."
        ),
        "voz": True,
        "pictogramas": True,
        "cronometro": True,
        "musica_suave": True,
        "alto_contraste": False,
        "silenciar_por_defecto": False,
        "botones_grandes": True,
        "lengua_senas": False,
        "subtitulos": False,
        "seleccion_por_mirada": True,
        "pausas": True,
    },
    "habla": {
        "id": "habla",
        "nombre": "Dificultad del habla / No verbal",
        "titulo": "Comunicación aumentativa (CAA)",
        "emoji": "💬",
        "color": "#C9A7F5",
        "color_suave": "#F4EDFF",
        "descripcion": (
            "Se comunica con pictogramas, señas y frases que el computador "
            "puede leer en voz alta."
        ),
        "descripcion_corta": (
            "Pictogramas, señas y voz para expresar lo que sientes."
        ),
        "modo_principal": "mensajero_magico",
        "modos": ["mensajero_magico", "aventura_visual"],
        "apoyos": [
            "Tablero de pictogramas",
            "Voz del computador",
            "Señas en video",
            "Respuestas con imágenes",
        ],
        "consejo": (
            "Puedes señalar una imagen o tocar una frase para que el pueblito "
            "te escuche."
        ),
        "voz": True,
        "pictogramas": True,
        "cronometro": True,
        "musica_suave": True,
        "alto_contraste": False,
        "silenciar_por_defecto": False,
        "botones_grandes": True,
        "lengua_senas": True,
        "subtitulos": True,
        "seleccion_por_mirada": False,
        "pausas": True,
    },
    "auditiva": {
        "id": "auditiva",
        "nombre": "Discapacidad auditiva",
        "titulo": "Aventura visual y señas",
        "emoji": "🤟",
        "color": "#FFD166",
        "color_suave": "#FFF8E1",
        "descripcion": (
            "Todo se aprende con imágenes, colores, texto grande y señas. "
            "También puedes activar el modo silencio."
        ),
        "descripcion_corta": (
            "Apoyos visuales, señas y subtítulos para aprender."
        ),
        "modo_principal": "aventura_visual",
        "modos": ["aventura_visual", "modo_silencio"],
        "apoyos": [
            "Apoyos visuales",
            "Señas en video",
            "Subtítulos",
            "Sin sonidos obligatorios",
        ],
        "consejo": (
            "Las instrucciones siempre tendrán una imagen o una seña que te "
            "acompañe."
        ),
        "voz": False,
        "pictogramas": True,
        "cronometro": True,
        "musica_suave": False,
        "alto_contraste": False,
        "silenciar_por_defecto": True,
        "botones_grandes": True,
        "lengua_senas": True,
        "subtitulos": True,
        "seleccion_por_mirada": False,
        "pausas": True,
    },
    "visual": {
        "id": "visual",
        "nombre": "Discapacidad visual",
        "titulo": "Explorador auditivo",
        "emoji": "🦯",
        "color": "#A8E6CF",
        "color_suave": "#E9FBF3",
        "descripcion": (
            "El Explorador Auditivo te acompaña con voz, sonidos y "
            "descripciones de todo lo que pasa."
        ),
        "descripcion_corta": (
            "Voz, sonidos y descripciones para explorar el pueblito."
        ),
        "modo_principal": "explorador_auditivo",
        "modos": ["explorador_auditivo"],
        "apoyos": [
            "Voz en todo momento",
            "Descripciones de audio",
            "Navegación por teclado",
            "Alto contraste",
        ],
        "consejo": (
            "Puedes moverte con el teclado. Cada botón te dirá en voz alta "
            "qué hace."
        ),
        "voz": True,
        "pictogramas": False,
        "cronometro": True,
        "musica_suave": True,
        "alto_contraste": True,
        "silenciar_por_defecto": False,
        "botones_grandes": True,
        "lengua_senas": False,
        "subtitulos": False,
        "seleccion_por_mirada": False,
        "pausas": True,
    },
    "tea_tdah": {
        "id": "tea_tdah",
        "nombre": "TEA / TDAH / Sensibilidad sensorial",
        "titulo": "Ritmo tranquilo",
        "emoji": "🌿",
        "color": "#FFB4A2",
        "color_suave": "#FFF0EC",
        "descripcion": (
            "Un ritmo tranquilo, sin cronómetros, con música suave, pausas y "
            "un espacio de calma."
        ),
        "descripcion_corta": (
            "Sin prisa, con música suave, pausas y un rincón de calma."
        ),
        "modo_principal": "ritmo_tranquilo",
        "modos": ["ritmo_tranquilo"],
        "apoyos": [
            "Sin cronómetros",
            "Música suave",
            "Pausas y cuna",
            "Instrucciones cortas",
        ],
        "consejo": "Puedes parar cuando lo necesites. El pueblito espera por ti.",
        "voz": True,
        "pictogramas": True,
        "cronometro": False,
        "musica_suave": True,
        "alto_contraste": False,
        "silenciar_por_defecto": False,
        "botones_grandes": True,
        "lengua_senas": False,
        "subtitulos": True,
        "seleccion_por_mirada": False,
        "pausas": True,
    },
}

# Alias pensado para pantallas que prefieran un nombre más corto.
PERFILES_DISCAPACIDAD = CONFIGURACION_DISCAPACIDADES


# =========================================================
# PERFIL DEL NIÑO
# =========================================================

@dataclass
class PerfilNino:
    """Datos de un niño y los apoyos que le acompañarán."""

    nombre: str
    edad: int
    discapacidad: str
    avatar: str = "🐣"
    id: str = field(default_factory=lambda: uuid4().hex)
    puntos: int = INITIAL_POINTS
    creado_en: str = field(
        default_factory=lambda: datetime.now().isoformat(timespec="seconds")
    )

    def __post_init__(self) -> None:
        self.nombre = " ".join(str(self.nombre).split()).strip()
        if not self.nombre:
            raise ValueError("El nombre del perfil no puede estar vacío.")
        if len(self.nombre) > 18:
            raise ValueError("El nombre puede tener máximo 18 caracteres.")

        if self.edad not in EDADES_DISPONIBLES:
            raise ValueError("La edad debe ser 6, 7 u 8 años.")

        if self.discapacidad not in CONFIGURACION_DISCAPACIDADES:
            raise ValueError(
                "La condición seleccionada no existe en la configuración."
            )

        if not str(self.avatar).strip():
            self.avatar = str(self.config["emoji"])

        if not isinstance(self.puntos, int) or self.puntos < 0:
            raise ValueError("Los puntos deben ser un número entero positivo.")

    # -------------------------
    # Propiedades de lectura
    # -------------------------

    @property
    def config(self) -> Dict[str, Any]:
        """Configuración completa de la condición del perfil."""
        return CONFIGURACION_DISCAPACIDADES[self.discapacidad]

    @property
    def modos(self) -> List[Dict[str, Any]]:
        """Modos de accesibilidad recomendados para este perfil."""
        return [
            MODOS_ACCESIBILIDAD[modo_id]
            for modo_id in self.config["modos"]
        ]

    @property
    def modo_principal(self) -> Dict[str, Any]:
        return MODOS_ACCESIBILIDAD[self.config["modo_principal"]]

    @property
    def nombre_discapacidad(self) -> str:
        return str(self.config["nombre"])

    @property
    def edad_texto(self) -> str:
        return f"{self.edad} años"

    @property
    def resumen(self) -> str:
        return f"{self.edad_texto} · {self.nombre_discapacidad}"

    # -------------------------
    # Serialización
    # -------------------------

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "edad": self.edad,
            "discapacidad": self.discapacidad,
            "avatar": self.avatar,
            "puntos": self.puntos,
            "creado_en": self.creado_en,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PerfilNino":
        if not isinstance(data, dict):
            raise TypeError("Los datos del perfil deben ser un diccionario.")

        return cls(
            id=str(data.get("id") or uuid4().hex),
            nombre=str(data.get("nombre", "")),
            edad=int(data.get("edad", 0)),
            discapacidad=str(data.get("discapacidad", "")),
            avatar=str(data.get("avatar") or "🐣"),
            puntos=int(data.get("puntos", INITIAL_POINTS)),
            creado_en=str(data.get("creado_en") or datetime.now().isoformat()),
        )

    def __str__(self) -> str:
        return f"{self.avatar} {self.nombre} ({self.resumen})"


# =========================================================
# ESTADO GLOBAL
# =========================================================

class AppState:
    """Estado compartido por todas las pantallas de la aplicación."""

    def __init__(self) -> None:
        self.current_screen: str = SCREEN_PROFILES
        self.language: str = DEFAULT_LANGUAGE
        self.points: int = INITIAL_POINTS

        self.perfiles: List[PerfilNino] = []
        self.perfil_activo: Optional[PerfilNino] = None

        # Modo de accesibilidad que se está usando ahora mismo.
        self.modo_accesibilidad: Optional[str] = None

        # Preferencias derivadas del perfil activo. Las pantallas pueden
        # consultarlas sin tener que leer la configuración completa.
        self.voz_activa: bool = True
        self.pictogramas_activos: bool = True
        self.cronometro_activo: bool = True
        self.musica_suave: bool = True
        self.alto_contraste: bool = False
        self.sonido_activo: bool = True
        self.botones_grandes: bool = True
        self.lengua_senas: bool = False
        self.subtitulos: bool = False
        self.seleccion_por_mirada: bool = False
        self.pausas_activas: bool = True

        self.mensaje_bienvenida: str = ""

    # -------------------------
    # Consultas
    # -------------------------

    @property
    def tiene_perfiles(self) -> bool:
        return bool(self.perfiles)

    @property
    def configuracion_actual(self) -> Dict[str, Any]:
        if self.perfil_activo is None:
            return {}
        return self.perfil_activo.config

    @property
    def modos_actuales(self) -> List[Dict[str, Any]]:
        if self.perfil_activo is None:
            return []
        return self.perfil_activo.modos

    @property
    def resumen_accesibilidad(self) -> str:
        modos = self.modos_actuales
        if not modos:
            return "Elige un perfil para preparar tus apoyos."
        return " + ".join(modo["nombre"] for modo in modos)

    # -------------------------
    # Gestión de perfiles
    # -------------------------

    def crear_perfil(
        self,
        nombre: str,
        edad: int,
        discapacidad: str,
        avatar: str = "🐣",
    ) -> PerfilNino:
        """Crea y registra un perfil nuevo."""
        perfil = PerfilNino(
            nombre=nombre,
            edad=edad,
            discapacidad=discapacidad,
            avatar=avatar,
        )
        return self.agregar_perfil(perfil)

    def agregar_perfil(self, perfil: PerfilNino) -> PerfilNino:
        if not isinstance(perfil, PerfilNino):
            raise TypeError("El perfil debe ser una instancia de PerfilNino.")

        if any(existente.id == perfil.id for existente in self.perfiles):
            raise ValueError("Ya existe un perfil con ese identificador.")

        self.perfiles.append(perfil)
        return perfil

    def seleccionar_perfil(self, perfil_o_id: Any) -> PerfilNino:
        """Marca un perfil como activo y aplica sus apoyos."""
        perfil = self._resolver_perfil(perfil_o_id)
        self.perfil_activo = perfil
        self._aplicar_configuracion(perfil)
        self.mensaje_bienvenida = (
            f"¡Hola, {perfil.nombre}! Tu aventura empieza hoy."
        )
        return perfil

    def actualizar_perfil(self, perfil: PerfilNino) -> PerfilNino:
        if not isinstance(perfil, PerfilNino):
            raise TypeError("El perfil debe ser una instancia de PerfilNino.")

        for indice, existente in enumerate(self.perfiles):
            if existente.id == perfil.id:
                self.perfiles[indice] = perfil
                if self.perfil_activo and self.perfil_activo.id == perfil.id:
                    self.seleccionar_perfil(perfil)
                return perfil

        raise ValueError("El perfil que intentas actualizar no existe.")

    def eliminar_perfil(self, perfil_o_id: Any) -> PerfilNino:
        perfil = self._resolver_perfil(perfil_o_id)
        self.perfiles = [
            existente
            for existente in self.perfiles
            if existente.id != perfil.id
        ]

        if self.perfil_activo and self.perfil_activo.id == perfil.id:
            self.cerrar_sesion()

        return perfil

    def _resolver_perfil(self, perfil_o_id: Any) -> PerfilNino:
        if isinstance(perfil_o_id, PerfilNino):
            for perfil in self.perfiles:
                if perfil.id == perfil_o_id.id:
                    return perfil
            raise ValueError("El perfil no está registrado en el estado.")

        if isinstance(perfil_o_id, str):
            for perfil in self.perfiles:
                if perfil.id == perfil_o_id:
                    return perfil
            raise ValueError("No se encontró un perfil con ese identificador.")

        raise TypeError("Debes indicar un perfil o su identificador.")

    # -------------------------
    # Accesibilidad
    # -------------------------

    def _aplicar_configuracion(self, perfil: PerfilNino) -> None:
        config = perfil.config
        self.modo_accesibilidad = str(config["modo_principal"])
        self.voz_activa = bool(config["voz"])
        self.pictogramas_activos = bool(config["pictogramas"])
        self.cronometro_activo = bool(config["cronometro"])
        self.musica_suave = bool(config["musica_suave"])
        self.alto_contraste = bool(config["alto_contraste"])
        self.sonido_activo = not bool(config["silenciar_por_defecto"])
        self.botones_grandes = bool(config["botones_grandes"])
        self.lengua_senas = bool(config["lengua_senas"])
        self.subtitulos = bool(config["subtitulos"])
        self.seleccion_por_mirada = bool(config["seleccion_por_mirada"])
        self.pausas_activas = bool(config["pausas"])

    def cambiar_modo(self, modo_id: str) -> str:
        """Cambia el modo de accesibilidad activo."""
        if modo_id not in MODOS_ACCESIBILIDAD:
            raise ValueError("El modo de accesibilidad no existe.")

        self.modo_accesibilidad = modo_id
        return modo_id

    # -------------------------
    # Navegación y sesión
    # -------------------------

    def change_screen(self, screen_name: str) -> None:
        if not isinstance(screen_name, str) or not screen_name.strip():
            raise ValueError("El nombre de la pantalla no es válido.")

        self.current_screen = screen_name

    # Alias en español para pantallas nuevas.
    cambiar_pantalla = change_screen

    def cerrar_sesion(self) -> None:
        """Vuelve a la selección de perfiles sin borrar los perfiles."""
        self.perfil_activo = None
        self.modo_accesibilidad = None
        self.mensaje_bienvenida = ""
        self.current_screen = SCREEN_PROFILES

    def reset(self) -> None:
        """Deja el estado como recién instalado."""
        self.current_screen = SCREEN_PROFILES
        self.language = DEFAULT_LANGUAGE
        self.points = INITIAL_POINTS
        self.perfiles.clear()
        self.perfil_activo = None
        self.modo_accesibilidad = None
        self.voz_activa = True
        self.pictogramas_activos = True
        self.cronometro_activo = True
        self.musica_suave = True
        self.alto_contraste = False
        self.sonido_activo = True
        self.botones_grandes = True
        self.lengua_senas = False
        self.subtitulos = False
        self.seleccion_por_mirada = False
        self.pausas_activas = True
        self.mensaje_bienvenida = ""

    # -------------------------
    # Serialización del estado
    # -------------------------

    def to_dict(self) -> Dict[str, Any]:
        return {
            "current_screen": self.current_screen,
            "language": self.language,
            "points": self.points,
            "perfiles": [perfil.to_dict() for perfil in self.perfiles],
            "perfil_activo_id": (
                self.perfil_activo.id if self.perfil_activo else None
            ),
            "modo_accesibilidad": self.modo_accesibilidad,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AppState":
        if not isinstance(data, dict):
            raise TypeError("Los datos del estado deben ser un diccionario.")

        estado = cls()
        estado.language = str(data.get("language") or DEFAULT_LANGUAGE)
        try:
            estado.points = int(data.get("points", INITIAL_POINTS))
        except (TypeError, ValueError):
            estado.points = INITIAL_POINTS

        estado.current_screen = str(
            data.get("current_screen") or SCREEN_PROFILES
        )

        perfiles_guardados = data.get("perfiles")
        if not isinstance(perfiles_guardados, list):
            perfiles_guardados = []

        for item in perfiles_guardados:
            try:
                estado.agregar_perfil(PerfilNino.from_dict(item))
            except (TypeError, ValueError, KeyError):
                # Un perfil dañado no debe impedir que se abra la app.
                continue

        perfil_activo_id = data.get("perfil_activo_id")
        if perfil_activo_id:
            try:
                estado.seleccionar_perfil(perfil_activo_id)
            except (TypeError, ValueError):
                pass

        modo = data.get("modo_accesibilidad")
        if modo in MODOS_ACCESIBILIDAD:
            estado.modo_accesibilidad = str(modo)

        return estado

    def __repr__(self) -> str:
        nombre = self.perfil_activo.nombre if self.perfil_activo else "sin perfil"
        return (
            f"AppState(perfil_activo={nombre!r}, "
            f"perfiles={len(self.perfiles)}, puntos={self.points})"
        )


# =========================================================
# INSTANCIA GLOBAL
# =========================================================

_estado_global: Optional[AppState] = None


def obtener_estado_global() -> AppState:
    """Devuelve la instancia global, creándola si hace falta."""
    global _estado_global
    if _estado_global is None:
        _estado_global = AppState()
    return _estado_global


def reiniciar_estado_global() -> AppState:
    """Reemplaza la instancia global por una nueva."""
    global _estado_global
    _estado_global = AppState()
    return _estado_global
