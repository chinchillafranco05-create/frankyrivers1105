import flet as ft


# ============================================================
# CONSTANTES VISUALES
# ============================================================

COLORES = {
    "fondo_principal": "#05070B",
    "fondo_secundario": "#070A12",
    "fondo_terciario": "#0B1020",
    "superficie": "#0F1422",
    "superficie_clara": "#111827",
    "gris_oscuro": "#1A2131",
    "texto_principal": "#FFFFFF",
    "texto_secundario": "#C9CDD5",
    "texto_tenue": "#8A90A0",
    "acento_dorado": "#D8B26A",
    "acento_dorado_oscuro": "#C89C4C",
    "borde_sutil": "#1A2131",
    "blanco_suave": "#F5F5F0",
}

ESPACIADOS = {
    "xs": 4,
    "sm": 8,
    "md": 16,
    "lg": 24,
    "xl": 32,
    "xxl": 48,
    "xxx": 64,
}

BORDES = {
    "sm": 8,
    "md": 16,
    "lg": 24,
    "xl": 32,
}

ANCHO_MAXIMO = 1400
ALTO_HEADER = 88
ALTO_HERO = 580
ALTO_CATEGORIA = 140
ALTO_PRODUCTO = 420
ALTO_BANNER = 180
ALTO_FOOTER = 90

# Rutas de imagenes locales (relativas a assets/, ver assets_dir en main.py).
# Para cambiar una ilustracion por una foto, basta reemplazar el archivo
# .svg por un .jpg o .png con el mismo nombre y extension aqui indicada,
# o cambiar el nombre de archivo en este diccionario.
IMAGENES = {
    "hero_principal": "images/hero_principal.svg",
    "hero_mini_1": "images/hero_mini_1.svg",
    "hero_mini_2": "images/hero_mini_2.svg",
    "hero_mini_3": "images/hero_mini_3.svg",
    "ideas_1": "images/ideas_1.svg",
    "ideas_2": "images/ideas_2.svg",
    "oferta_especial": "images/oferta_especial.svg",
    "macbook_air_m3": "images/macbook_air_m3.svg",
    "iphone_16_pro": "images/iphone_16_pro.svg",
    "regalo_perfecto": "images/regalo_perfecto.svg",
}


def borde_todos(ancho: float, color: str) -> ft.Border:
    lado = ft.BorderSide(width=ancho, color=color)
    return ft.Border(top=lado, right=lado, bottom=lado, left=lado)


# ============================================================
# COMPONENTES REUTILIZABLES
# ============================================================

def contenedor_principal(contenido: ft.Control) -> ft.Container:
    return ft.Container(
        content=contenido,
        width=ANCHO_MAXIMO,
        alignment=ft.Alignment(0, 0),
        padding=ft.Padding(
            left=ESPACIADOS["lg"],
            right=ESPACIADOS["lg"],
            top=0,
            bottom=0
        ),
    )


def texto_estilo(
    valor: str,
    tamanio: int = 14,
    peso: str = ft.FontWeight.NORMAL,
    color: str = COLORES["texto_principal"],
    alineacion: ft.TextAlign = ft.TextAlign.LEFT,
    altura_linea: float = 1.3,
) -> ft.Text:

    return ft.Text(
        value=valor,
        size=tamanio,
        weight=peso,
        color=color,
        text_align=alineacion,
        style=ft.TextStyle(height=altura_linea),
    )


def boton_primario(texto: str, ancho: float = None) -> ft.Container:
    return ft.Container(
        content=texto_estilo(
            texto,
            tamanio=14,
            peso=ft.FontWeight.W_600,
            color=COLORES["fondo_principal"]
        ),
        bgcolor=COLORES["acento_dorado"],
        border_radius=BORDES["xl"],
        padding=ft.Padding(
            left=ESPACIADOS["xl"],
            right=ESPACIADOS["xl"],
            top=ESPACIADOS["md"],
            bottom=ESPACIADOS["md"]
        ),
        width=ancho,
        alignment=ft.Alignment(0, 0),
    )


def icono_simple(
    nombre: str,
    tamanio: int = 20,
    color: str = COLORES["texto_secundario"]
) -> ft.Icon:
    return ft.Icon(
        icon=nombre,
        size=tamanio,
        color=color
    )


def placeholder_imagen(
    ancho: float,
    alto: float,
    color_fondo: str = COLORES["superficie"]
) -> ft.Container:
    return ft.Container(
        width=ancho,
        height=alto,
        bgcolor=color_fondo,
        border_radius=BORDES["md"],
        alignment=ft.Alignment(0, 0),
        content=icono_simple(
            ft.Icons.IMAGE,
            tamanio=32,
            color=COLORES["texto_tenue"]
        ),
    )


def imagen_local(
    ruta: str,
    ancho: float,
    alto: float
) -> ft.Image:
    # Imagen local desde assets/ (ver IMAGENES y assets_dir en main.py).
    return ft.Image(
        src=ruta,
        width=ancho,
        height=alto,
        fit=ft.BoxFit.COVER,
        border_radius=BORDES["md"],
    )


# ============================================================
# HEADER
# ============================================================

def crear_header() -> ft.Container:

    logo = ft.Row(
        controls=[
            ft.Container(
                content=icono_simple(
                    ft.Icons.MEMORY,
                    tamanio=28,
                    color=COLORES["acento_dorado"]
                ),
                bgcolor=COLORES["fondo_principal"],
                border_radius=BORDES["sm"],
                padding=ESPACIADOS["sm"],
            ),
            texto_estilo(
                "TechStore",
                tamanio=30,
                peso=ft.FontWeight.BOLD
            ),
        ],
        spacing=ESPACIADOS["sm"],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    menu_items = [
        ("Productos", False),
        ("Categorías", False),
        ("Novedades", False),
        ("Soporte", False),
        ("Nosotros", True),
    ]

    menu = ft.Row(
        controls=[
            ft.Container(
                content=texto_estilo(
                    nombre,
                    tamanio=15,
                    peso=ft.FontWeight.W_600 if resaltado else ft.FontWeight.W_500,
                    color=COLORES["acento_dorado"] if resaltado else COLORES["texto_secundario"]
                ),
                padding=ft.Padding(
                    left=ESPACIADOS["md"],
                    right=ESPACIADOS["md"],
                    top=ESPACIADOS["xs"],
                    bottom=ESPACIADOS["xs"]
                ),
                border_radius=BORDES["sm"],
                ink=True,
                on_click=lambda e: None,
            )
            for nombre, resaltado in menu_items
        ],
        spacing=ESPACIADOS["xs"],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    barra_busqueda = ft.Container(
        content=ft.Row(
            controls=[
                icono_simple(
                    ft.Icons.SEARCH,
                    tamanio=18,
                    color=COLORES["texto_tenue"]
                ),
                ft.TextField(
                    hint_text="Busca lo extraordinario...",
                    hint_style=ft.TextStyle(
                        size=14,
                        color=COLORES["texto_tenue"]
                    ),
                    text_style=ft.TextStyle(
                        size=14,
                        color=COLORES["texto_principal"]
                    ),
                    border=ft.InputBorder.NONE,
                    bgcolor=ft.Colors.TRANSPARENT,
                    cursor_color=COLORES["acento_dorado"],
                    expand=True,
                ),
            ],
            spacing=ESPACIADOS["sm"],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=COLORES["superficie"],
        border_radius=BORDES["xl"],
        padding=ft.Padding(
            left=ESPACIADOS["md"],
            right=ESPACIADOS["md"],
            top=ESPACIADOS["xs"],
            bottom=ESPACIADOS["xs"]
        ),
        width=320,
        border=borde_todos(1, COLORES["borde_sutil"]),
    )

    iconos_derecha = ft.Row(
        controls=[
            ft.Container(
                content=icono_simple(icono, tamanio=22),
                bgcolor=COLORES["superficie"],
                border_radius=BORDES["md"],
                padding=ESPACIADOS["sm"],
                border=borde_todos(1, COLORES["borde_sutil"]),
            )
            for icono in [
                ft.Icons.PERSON_OUTLINE,
                ft.Icons.FAVORITE_BORDER,
                ft.Icons.SHOPPING_CART_OUTLINED
            ]
        ],
        spacing=ESPACIADOS["sm"],
    )

    header_contenido = ft.Row(
        controls=[
            logo,
            ft.Container(expand=True),
            menu,
            ft.Container(expand=True),
            barra_busqueda,
            ft.Container(width=ESPACIADOS["md"]),
            iconos_derecha,
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    return ft.Container(
        content=contenedor_principal(header_contenido),
        height=ALTO_HEADER,
        bgcolor=COLORES["fondo_principal"],
        border=ft.Border(
            bottom=ft.BorderSide(1, COLORES["borde_sutil"])
        ),
    )


# ============================================================
# HERO PRINCIPAL
# ============================================================

def crear_hero() -> ft.Container:

    texto_navidad = ft.Container(
        content=ft.Row(
            controls=[
                ft.Container(
                    width=40,
                    height=2,
                    bgcolor=COLORES["acento_dorado"],
                    border_radius=1
                ),
                ft.Container(width=ESPACIADOS["sm"]),
                texto_estilo(
                    "NAVIDAD 2026",
                    tamanio=12,
                    peso=ft.FontWeight.W_600,
                    color=COLORES["acento_dorado"]
                ),
            ],
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        margin=ft.Margin(0, 0, 0, ESPACIADOS["lg"]),
    )

    titulo_hero = ft.Column(
        controls=[
            texto_estilo(
                "Un futuro",
                tamanio=72,
                peso=ft.FontWeight.BOLD,
                color=COLORES["texto_principal"],
                altura_linea=1.1
            ),
            texto_estilo(
                "más cerca",
                tamanio=72,
                peso=ft.FontWeight.BOLD,
                color=COLORES["acento_dorado"],
                altura_linea=1.1
            ),
        ],
        spacing=0,
        tight=True,
    )

    subtitulo_hero = ft.Container(
        content=texto_estilo(
            "Tecnología que inspira, conecta y transforma esta Navidad.",
            tamanio=18,
            color=COLORES["texto_secundario"],
            altura_linea=1.5,
        ),
        margin=ft.Margin(
            left=0,
            right=0,
            top=ESPACIADOS["lg"],
            bottom=ESPACIADOS["xl"]
        ),
        width=420,
    )

    boton_hero = boton_primario("Explorar ahora", ancho=200)

    columna_izquierda = ft.Column(
        controls=[
            texto_navidad,
            titulo_hero,
            subtitulo_hero,
            boton_hero
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.START,
        spacing=0,
    )

    laptop = ft.Container(
        content=imagen_local(
            IMAGENES["hero_principal"], 320, 220
        ),
        margin=ft.Margin(0, 0, 0, ESPACIADOS["md"]),
    )

    dispositivos = ft.Row(
        controls=[
            imagen_local(IMAGENES["hero_mini_1"], 100, 160),
            imagen_local(IMAGENES["hero_mini_2"], 100, 160),
            imagen_local(IMAGENES["hero_mini_3"], 100, 160),
        ],
        spacing=ESPACIADOS["sm"],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    columna_central = ft.Container(
        content=ft.Column(
            controls=[laptop, dispositivos],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
        ),
        expand=True,
        alignment=ft.Alignment(0, 0),
    )

    panel_derecho = ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(
                    content=texto_estilo(
                        "REGALA IDEAS\nQUE CREAN\nHISTORIAS",
                        tamanio=22,
                        peso=ft.FontWeight.BOLD,
                        color=COLORES["texto_principal"],
                        alineacion=ft.TextAlign.CENTER,
                        altura_linea=1.3,
                    ),
                    margin=ft.Margin(0, 0, 0, ESPACIADOS["xl"]),
                ),
                ft.Column(
                    controls=[
                        imagen_local(IMAGENES["ideas_1"], 200, 120),
                        ft.Container(height=ESPACIADOS["md"]),
                        imagen_local(IMAGENES["ideas_2"], 200, 120),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
        ),
        width=280,
        padding=ESPACIADOS["xl"],
        bgcolor=COLORES["superficie"],
        border_radius=BORDES["xl"],
        border=borde_todos(1, COLORES["borde_sutil"]),
    )

    hero_contenido = ft.Row(
        controls=[
            ft.Container(
                content=columna_izquierda,
                width=480,
                padding=ft.Padding(
                    left=0,
                    right=ESPACIADOS["xl"],
                    top=0,
                    bottom=0
                )
            ),
            ft.Container(
                content=columna_central,
                expand=True
            ),
            ft.Container(
                content=panel_derecho,
                padding=ft.Padding(
                    left=ESPACIADOS["xl"],
                    right=0,
                    top=0,
                    bottom=0
                )
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    indicadores = ft.Row(
        controls=[
            ft.Container(
                width=10 if i == 0 else 8,
                height=8,
                border_radius=4,
                bgcolor=COLORES["acento_dorado"] if i == 0 else COLORES["texto_tenue"],
                animate=ft.Animation(
                    300,
                    ft.AnimationCurve.EASE_OUT
                ),
            )
            for i in range(3)
        ],
        spacing=ESPACIADOS["xs"],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    return ft.Container(
        content=contenedor_principal(
            ft.Column(
                controls=[
                    ft.Container(
                        content=hero_contenido,
                        expand=True
                    ),
                    ft.Container(
                        content=indicadores,
                        margin=ft.Margin(
                            left=0,
                            right=0,
                            top=ESPACIADOS["xl"],
                            bottom=0
                        )
                    ),
                ],
                spacing=0,
            )
        ),
        height=ALTO_HERO,
        bgcolor=COLORES["fondo_principal"],
    )


# ============================================================
# CATEGORÍAS
# ============================================================

def tarjeta_categoria(nombre: str, icono: str) -> ft.Container:
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(
                    content=icono_simple(
                        icono,
                        tamanio=36,
                        color=COLORES["acento_dorado"]
                    ),
                    width=72,
                    height=72,
                    bgcolor=COLORES["superficie"],
                    border_radius=BORDES["lg"],
                    alignment=ft.Alignment(0, 0),
                    border=borde_todos(1, COLORES["borde_sutil"]),
                ),
                ft.Container(
                    content=texto_estilo(
                        nombre,
                        tamanio=13,
                        peso=ft.FontWeight.W_500,
                        alineacion=ft.TextAlign.CENTER
                    ),
                    margin=ft.Margin(
                        left=0,
                        right=0,
                        top=ESPACIADOS["sm"],
                        bottom=0
                    ),
                    width=110,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
        ),
        width=130,
        height=ALTO_CATEGORIA,
        padding=ESPACIADOS["md"],
        bgcolor=COLORES["fondo_secundario"],
        border_radius=BORDES["lg"],
        border=borde_todos(1, COLORES["borde_sutil"]),
        ink=True,
        on_click=lambda e: None,
    )


def crear_categorias() -> ft.Container:

    categorias = [
        ("Laptops", ft.Icons.LAPTOP_MAC),
        ("Smartphones", ft.Icons.SMARTPHONE),
        ("Audio", ft.Icons.HEADPHONES),
        ("Gaming", ft.Icons.SPORTS_ESPORTS),
        ("Hogar Inteligente", ft.Icons.HOME_OUTLINED),
        ("Cámaras", ft.Icons.CAMERA_ALT),
        ("Accesorios", ft.Icons.WATCH),
        ("Más Categorías", ft.Icons.MORE_HORIZ),
    ]

    return ft.Container(
        content=contenedor_principal(
            ft.Row(
                controls=[
                    tarjeta_categoria(nombre, icono)
                    for nombre, icono in categorias
                ],
                spacing=ESPACIADOS["md"],
                scroll=ft.ScrollMode.AUTO,
            )
        ),
        margin=ft.Margin(
            left=0,
            right=0,
            top=ESPACIADOS["xxl"],
            bottom=ESPACIADOS["xxl"]
        ),
    )


# ============================================================
# TARJETA PROMOCIONAL IZQUIERDA
# ============================================================

def crear_promo_izquierda() -> ft.Container:
    return ft.Container(
        content=ft.Column(
            controls=[
                texto_estilo(
                    "OFERTAS ESPECIALES",
                    tamanio=11,
                    peso=ft.FontWeight.W_600,
                    color=COLORES["acento_dorado"]
                ),
                ft.Container(height=ESPACIADOS["sm"]),
                texto_estilo(
                    "Tecnología para\nmomentos reales",
                    tamanio=28,
                    peso=ft.FontWeight.BOLD,
                    altura_linea=1.2
                ),
                ft.Container(height=ESPACIADOS["xl"]),
                ft.Container(
                    content=texto_estilo(
                        "Ver ofertas",
                        tamanio=13,
                        peso=ft.FontWeight.W_600,
                        color=COLORES["acento_dorado"]
                    ),
                    padding=ft.Padding(
                        left=ESPACIADOS["md"],
                        right=ESPACIADOS["md"],
                        top=ESPACIADOS["sm"],
                        bottom=ESPACIADOS["sm"]
                    ),
                    border=borde_todos(1, COLORES["acento_dorado"]),
                    border_radius=BORDES["md"],
                ),
                ft.Container(expand=True),
                imagen_local(IMAGENES["oferta_especial"], 280, 200),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        width=340,
        height=ALTO_PRODUCTO,
        padding=ESPACIADOS["xl"],
        bgcolor=COLORES["superficie"],
        border_radius=BORDES["xl"],
        border=borde_todos(1, COLORES["borde_sutil"]),
    )


# ============================================================
# PRODUCTOS
# ============================================================

def tarjeta_producto(
    nombre: str,
    descripcion: str,
    precio: str,
    imagen_color: str = COLORES["blanco_suave"],
    imagen: str = None
) -> ft.Container:

    # Si el producto tiene imagen asignada se muestra; si no, el marcador.
    imagen_producto = (
        imagen_local(imagen, 200, 160)
        if imagen
        else placeholder_imagen(200, 160, imagen_color)
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                imagen_producto,
                ft.Container(height=ESPACIADOS["md"]),
                texto_estilo(
                    nombre,
                    tamanio=16,
                    peso=ft.FontWeight.W_600,
                    color=COLORES["fondo_principal"]
                ),
                ft.Container(height=ESPACIADOS["xs"]),
                texto_estilo(
                    descripcion,
                    tamanio=13,
                    color=COLORES["texto_tenue"]
                ),
                ft.Container(height=ESPACIADOS["md"]),
                ft.Row(
                    controls=[
                        texto_estilo(
                            precio,
                            tamanio=18,
                            peso=ft.FontWeight.BOLD,
                            color=COLORES["fondo_principal"]
                        ),
                        ft.Container(expand=True),
                        ft.Container(
                            content=icono_simple(
                                ft.Icons.ADD_SHOPPING_CART,
                                tamanio=20,
                                color=COLORES["fondo_principal"]
                            ),
                            width=44,
                            height=44,
                            bgcolor=COLORES["acento_dorado"],
                            border_radius=BORDES["md"],
                            alignment=ft.Alignment(0, 0),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
            ],
            spacing=0,
        ),
        width=260,
        height=ALTO_PRODUCTO,
        padding=ESPACIADOS["lg"],
        bgcolor=COLORES["blanco_suave"],
        border_radius=BORDES["xl"],
        border=borde_todos(1, "#E0E0E0"),
    )


def crear_productos() -> ft.Container:

    header_productos = ft.Row(
        controls=[
            texto_estilo(
                "Productos que inspiran",
                tamanio=24,
                peso=ft.FontWeight.BOLD
            ),
            ft.Container(expand=True),
            ft.TextButton(
                content=texto_estilo(
                    "Ver todos",
                    tamanio=14,
                    peso=ft.FontWeight.W_500,
                    color=COLORES["acento_dorado"]
                ),
                style=ft.ButtonStyle(
                    padding=ft.Padding(
                        left=ESPACIADOS["md"],
                        right=ESPACIADOS["md"],
                        top=ESPACIADOS["sm"],
                        bottom=ESPACIADOS["sm"]
                    )
                ),
                on_click=lambda e: None,
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    # El ultimo valor es la ruta de la imagen del producto (ver IMAGENES);
    # None mantiene el marcador gris para ese producto.
    productos = [
        ("MacBook Air M3", 'Chip M3 · 13.6" · 8GB RAM', "$999.00", "#F0F0F0", IMAGENES["macbook_air_m3"]),
        ("iPhone 16 Pro", 'A18 Pro · 6.3" · 128GB', "$1,199.00", "#F0F0F0", IMAGENES["iphone_16_pro"]),
        ("AirPods Pro 2", "Cancelación activa · USB-C", "$249.00", "#F0F0F0", None),
        ("Apple Watch S10", "GPS · 46mm · Titanio", "$399.00", "#F0F0F0", None),
    ]

    fila_productos = ft.Row(
        controls=[
            tarjeta_producto(nombre, desc, precio, color, imagen)
            for nombre, desc, precio, color, imagen in productos
        ],
        spacing=ESPACIADOS["md"],
        scroll=ft.ScrollMode.AUTO,
    )

    return ft.Container(
        content=contenedor_principal(
            ft.Column(
                controls=[
                    header_productos,
                    ft.Container(height=ESPACIADOS["lg"]),
                    fila_productos
                ],
                spacing=0,
            )
        ),
        margin=ft.Margin(
            left=0,
            right=0,
            top=ESPACIADOS["xxl"],
            bottom=ESPACIADOS["xxl"]
        ),
    )


# ============================================================
# TARJETA PROMOCIONAL DERECHA
# ============================================================

def crear_promo_derecha() -> ft.Container:
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(
                    content=texto_estilo(
                        "EL REGALO\nPERFECTO EXISTE",
                        tamanio=24,
                        peso=ft.FontWeight.BOLD,
                        alineacion=ft.TextAlign.CENTER,
                        altura_linea=1.2,
                    ),
                    margin=ft.Margin(0, 0, 0, ESPACIADOS["md"]),
                ),
                ft.Container(
                    content=texto_estilo(
                        "Esta Navidad, haz que la tecnología diga más.",
                        tamanio=14,
                        color=COLORES["texto_secundario"],
                        alineacion=ft.TextAlign.CENTER,
                        altura_linea=1.5,
                    ),
                    margin=ft.Margin(0, 0, 0, ESPACIADOS["xl"]),
                    width=260,
                ),
                ft.Container(
                    content=texto_estilo(
                        "Inspirarte",
                        tamanio=13,
                        peso=ft.FontWeight.W_600,
                        color=COLORES["fondo_principal"]
                    ),
                    bgcolor=COLORES["acento_dorado"],
                    border_radius=BORDES["md"],
                    padding=ft.Padding(
                        left=ESPACIADOS["xl"],
                        right=ESPACIADOS["xl"],
                        top=ESPACIADOS["sm"],
                        bottom=ESPACIADOS["sm"]
                    ),
                    alignment=ft.Alignment(0, 0),
                    width=160,
                ),
                ft.Container(expand=True),
                imagen_local(IMAGENES["regalo_perfecto"], 280, 200),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        width=340,
        height=ALTO_PRODUCTO,
        padding=ESPACIADOS["xl"],
        bgcolor=COLORES["superficie"],
        border_radius=BORDES["xl"],
        border=borde_todos(1, COLORES["borde_sutil"]),
    )


# ============================================================
# BANNER HORIZONTAL
# ============================================================

def crear_banner() -> ft.Container:

    contenido_banner = ft.Row(
        controls=[
            ft.Container(
                content=ft.Column(
                    controls=[
                        texto_estilo(
                            "MÁS QUE TECNOLOGÍA",
                            tamanio=12,
                            peso=ft.FontWeight.W_600,
                            color=COLORES["acento_dorado"]
                        ),
                        ft.Container(height=ESPACIADOS["sm"]),
                        texto_estilo(
                            "Experiencias\nque permanecen",
                            tamanio=36,
                            peso=ft.FontWeight.BOLD,
                            altura_linea=1.1
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=0,
                ),
                width=450,
                padding=ft.Padding(
                    left=ESPACIADOS["xxl"],
                    right=0,
                    top=0,
                    bottom=0
                ),
            ),
            ft.Container(
                content=placeholder_imagen(
                    500,
                    ALTO_BANNER - 40,
                    COLORES["gris_oscuro"]
                ),
                expand=True,
                alignment=ft.Alignment(1, 0),
                padding=ft.Padding(
                    left=0,
                    right=ESPACIADOS["xxl"],
                    top=0,
                    bottom=0
                ),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    return ft.Container(
        content=contenedor_principal(contenido_banner),
        height=ALTO_BANNER,
        margin=ft.Margin(
            left=0,
            right=0,
            top=ESPACIADOS["xxl"],
            bottom=ESPACIADOS["xxl"]
        ),
        bgcolor=COLORES["fondo_secundario"],
        border_radius=BORDES["xl"],
        border=borde_todos(1, COLORES["borde_sutil"]),
    )


# ============================================================
# FOOTER
# ============================================================

def crear_footer() -> ft.Container:

    logo_footer = ft.Row(
        controls=[
            ft.Container(
                content=icono_simple(
                    ft.Icons.MEMORY,
                    tamanio=24,
                    color=COLORES["acento_dorado"]
                ),
                bgcolor=COLORES["fondo_principal"],
                border_radius=BORDES["sm"],
                padding=ESPACIADOS["sm"],
            ),
            texto_estilo(
                "TechStore",
                tamanio=24,
                peso=ft.FontWeight.BOLD
            ),
        ],
        spacing=ESPACIADOS["sm"],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    texto_centro = texto_estilo(
        "Tecnología para un mejor mañana",
        tamanio=14,
        color=COLORES["texto_tenue"]
    )

    enlaces = ft.Row(
        controls=[
            ft.TextButton(
                content=texto_estilo(
                    nombre,
                    tamanio=13,
                    color=COLORES["texto_secundario"]
                ),
                style=ft.ButtonStyle(
                    padding=ft.Padding(
                        left=ESPACIADOS["sm"],
                        right=ESPACIADOS["sm"],
                        top=0,
                        bottom=0
                    )
                ),
                on_click=lambda e: None,
            )
            for nombre in [
                "Términos",
                "Privacidad",
                "Contacto"
            ]
        ],
        spacing=ESPACIADOS["xs"],
    )

    iconos_sociales = ft.Row(
        controls=[
            ft.Container(
                content=icono_simple(icono, tamanio=18),
                width=36,
                height=36,
                bgcolor=COLORES["superficie"],
                border_radius=BORDES["md"],
                alignment=ft.Alignment(0, 0),
                border=borde_todos(1, COLORES["borde_sutil"]),
            )
            for icono in [
                ft.Icons.CAMERA_ALT,
                ft.Icons.ONDEMAND_VIDEO,
                ft.Icons.MUSIC_NOTE,
                ft.Icons.FACEBOOK,
                ft.Icons.ALTERNATE_EMAIL,
            ]
        ],
        spacing=ESPACIADOS["sm"],
    )

    footer_contenido = ft.Row(
        controls=[
            logo_footer,
            ft.Container(expand=True),
            ft.Column(
                controls=[
                    texto_centro,
                    ft.Container(height=ESPACIADOS["sm"]),
                    enlaces
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
            ),
            ft.Container(expand=True),
            iconos_sociales,
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    return ft.Container(
        content=contenedor_principal(footer_contenido),
        height=ALTO_FOOTER,
        bgcolor=COLORES["fondo_principal"],
        border=ft.Border(
            top=ft.BorderSide(1, COLORES["borde_sutil"])
        ),
    )


# ============================================================
# PÁGINA COMPLETA
# ============================================================

def crear_pagina() -> ft.Column:
    return ft.Column(
        controls=[
            crear_header(),
            crear_hero(),
            crear_categorias(),
            ft.Container(
                content=contenedor_principal(
                    ft.Row(
                        controls=[
                            crear_promo_izquierda(),
                            ft.Container(width=ESPACIADOS["md"]),
                            ft.Container(
                                content=crear_productos(),
                                expand=True
                            ),
                            ft.Container(width=ESPACIADOS["md"]),
                            crear_promo_derecha(),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                    )
                ),
                margin=ft.Margin(
                    left=0,
                    right=0,
                    top=ESPACIADOS["xxl"],
                    bottom=ESPACIADOS["xxl"]
                ),
            ),
            crear_banner(),
            crear_footer(),
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
    )


# ============================================================
# EXPORTACIÓN
# ============================================================

__all__ = [
    "crear_pagina",
    "COLORES",
    "ESPACIADOS",
    "BORDES",
    "ANCHO_MAXIMO"
]