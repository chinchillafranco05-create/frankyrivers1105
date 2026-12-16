import flet as ft
from backend.carrito import agregar_al_carrito, ver_carrito, actualizar_cantidad_carrito, eliminar_del_carrito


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

def crear_header(
    on_cart_click=None,
    cart_count: int = 0,
    badge_container_ref: ft.Ref[ft.Container] = None,
    badge_text_ref: ft.Ref[ft.Text] = None,
) -> ft.Container:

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

    def _crear_icono_con_contador(icono: str, contador: int = 0, on_click=None) -> ft.Stack:
        badge = ft.Container(
            ref=badge_container_ref,
            content=ft.Text(
                ref=badge_text_ref,
                value=str(contador) if contador <= 99 else "99+",
                size=10,
                weight=ft.FontWeight.BOLD,
                color=COLORES["fondo_principal"],
                text_align=ft.TextAlign.CENTER,
            ),
            width=18,
            height=18,
            bgcolor=COLORES["acento_dorado"],
            border_radius=9,
            alignment=ft.Alignment(0, 0),
            right=-6,
            top=-6,
            visible=contador > 0,
        )
        return ft.Stack(
            controls=[
                ft.Container(
                    content=icono_simple(icono, tamanio=22),
                    bgcolor=COLORES["superficie"],
                    border_radius=BORDES["md"],
                    padding=ESPACIADOS["sm"],
                    border=borde_todos(1, COLORES["borde_sutil"]),
                    ink=True,
                    on_click=on_click,
                ),
                badge,
            ]
        )

    iconos_derecha = ft.Row(
        controls=[
            ft.Container(
                content=icono_simple(ft.Icons.PERSON_OUTLINE, tamanio=22),
                bgcolor=COLORES["superficie"],
                border_radius=BORDES["md"],
                padding=ESPACIADOS["sm"],
                border=borde_todos(1, COLORES["borde_sutil"]),
            ),
            ft.Container(
                content=icono_simple(ft.Icons.FAVORITE_BORDER, tamanio=22),
                bgcolor=COLORES["superficie"],
                border_radius=BORDES["md"],
                padding=ESPACIADOS["sm"],
                border=borde_todos(1, COLORES["borde_sutil"]),
            ),
            _crear_icono_con_contador(
                ft.Icons.SHOPPING_CART_OUTLINED,
                contador=cart_count,
                on_click=on_cart_click
            ),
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
    imagen: str = None,
    producto_id: int = None,
    on_add_to_cart=None
) -> ft.Container:

    # Si el producto tiene imagen asignada se muestra; si no, el marcador.
    imagen_producto = (
        imagen_local(imagen, 200, 160)
        if imagen
        else placeholder_imagen(200, 160, imagen_color)
    )

    def _on_add_click(e):
        if on_add_to_cart and producto_id is not None:
            on_add_to_cart(producto_id)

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
                            ink=True,
                            on_click=_on_add_click,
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


def crear_productos(on_add_to_cart=None, on_view_all=None) -> ft.Container:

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
                on_click=on_view_all,
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    productos_destacados = obtener_productos()[:4]

    fila_productos = ft.Row(
        controls=[
            tarjeta_producto(
                p["nombre"],
                p["descripcion"],
                p["precio"],
                p.get("color", COLORES["blanco_suave"]),
                p.get("imagen"),
                producto_id=p["id"],
                on_add_to_cart=on_add_to_cart
            )
            for p in productos_destacados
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
# TODOS LOS PRODUCTOS (CATÁLOGO COMPLETO)
# ============================================================

def crear_todos_los_productos(on_add_to_cart=None) -> ft.Container:

    header_todos = ft.Row(
        controls=[
            texto_estilo(
                "Todos los productos",
                tamanio=24,
                peso=ft.FontWeight.BOLD
            ),
        ],
        alignment=ft.MainAxisAlignment.START,
    )

    productos = obtener_productos()

    if not productos:
        estado_vacio = ft.Container(
            content=ft.Column(
                controls=[
                    icono_simple(ft.Icons.INVENTORY_2, tamanio=48, color=COLORES["texto_tenue"]),
                    ft.Container(height=ESPACIADOS["md"]),
                    texto_estilo(
                        "No hay productos disponibles",
                        tamanio=18,
                        peso=ft.FontWeight.W_500,
                        color=COLORES["texto_secundario"],
                        alineacion=ft.TextAlign.CENTER
                    ),
                    ft.Container(height=ESPACIADOS["sm"]),
                    texto_estilo(
                        "El catálogo está vacío en este momento.",
                        tamanio=14,
                        color=COLORES["texto_tenue"],
                        alineacion=ft.TextAlign.CENTER
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
            ),
            alignment=ft.Alignment(0, 0),
            padding=ESPACIADOS["xxx"],
        )
        return ft.Container(
            content=contenedor_principal(
                ft.Column(
                    controls=[
                        header_todos,
                        ft.Container(height=ESPACIADOS["lg"]),
                        estado_vacio,
                    ],
                    spacing=0,
                )
            ),
            key=ft.ScrollKey("todos_los_productos"),
            margin=ft.Margin(
                left=0,
                right=0,
                top=ESPACIADOS["xxl"],
                bottom=ESPACIADOS["xxl"]
            ),
        )

    # Breakpoints de cuadrícula: xs=1 col, sm=2 cols, md=3 cols, lg/xl=4 cols
    grid_productos = ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=tarjeta_producto(
                    p["nombre"],
                    p["descripcion"],
                    p["precio"],
                    p.get("color", COLORES["blanco_suave"]),
                    p.get("imagen"),
                    producto_id=p["id"],
                    on_add_to_cart=on_add_to_cart
                ),
                col={"xs": 12, "sm": 6, "md": 4, "lg": 3, "xl": 3},
                alignment=ft.Alignment(0, 0),
            )
            for p in productos
        ],
        spacing=ESPACIADOS["md"],
        run_spacing=ESPACIADOS["md"],
        columns=12,
    )

    return ft.Container(
        content=contenedor_principal(
            ft.Column(
                controls=[
                    header_todos,
                    ft.Container(height=ESPACIADOS["lg"]),
                    grid_productos,
                ],
                spacing=0,
            )
        ),
        key=ft.ScrollKey("todos_los_productos"),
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
# CARRITO DE COMPRAS - PANEL LATERAL
# ============================================================

def _formatear_precio(valor: str) -> str:
    try:
        from decimal import Decimal
        d = Decimal(valor.replace("$", "").replace(",", "").strip())
        return f"${d:,.2f}"
    except Exception:
        return valor


def crear_item_carrito(
    item: dict,
    on_cantidad_cambio,
    on_eliminar
) -> ft.Container:
    imagen_item = (
        imagen_local(item["imagen"], 60, 60)
        if item.get("imagen")
        else placeholder_imagen(60, 60, COLORES["superficie"])
    )

    puede_disminuir = item["cantidad"] > 1

    def _on_disminuir(e):
        if puede_disminuir:
            on_cantidad_cambio(item["id"], item["cantidad"] - 1)

    def _on_aumentar(e):
        on_cantidad_cambio(item["id"], item["cantidad"] + 1)

    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Container(
                    content=imagen_item,
                    width=60,
                    height=60,
                    border_radius=BORDES["md"],
                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                ),
                ft.Container(width=ESPACIADOS["md"]),
                ft.Column(
                    controls=[
                        texto_estilo(
                            item["nombre"],
                            tamanio=14,
                            peso=ft.FontWeight.W_600,
                            color=COLORES["texto_principal"]
                        ),
                        ft.Container(height=ESPACIADOS["xs"]),
                        texto_estilo(
                            f"{item['precio_formateado']} c/u",
                            tamanio=12,
                            color=COLORES["texto_tenue"]
                        ),
                        ft.Container(height=ESPACIADOS["sm"]),
                        ft.Row(
                            controls=[
                                ft.Container(
                                    content=icono_simple(
                                        ft.Icons.REMOVE,
                                        tamanio=16,
                                        color=COLORES["texto_principal"] if puede_disminuir else COLORES["texto_tenue"],
                                    ),
                                    width=32,
                                    height=32,
                                    bgcolor=COLORES["superficie"] if puede_disminuir else COLORES["gris_oscuro"],
                                    border_radius=BORDES["sm"],
                                    alignment=ft.Alignment(0, 0),
                                    ink=puede_disminuir,
                                    on_click=_on_disminuir if puede_disminuir else None,
                                    tooltip="Disminuir" if puede_disminuir else "Usa eliminar para quitar",
                                ),
                                ft.Container(
                                    content=texto_estilo(
                                        str(item["cantidad"]),
                                        tamanio=14,
                                        peso=ft.FontWeight.W_600,
                                        color=COLORES["texto_principal"],
                                        alineacion=ft.TextAlign.CENTER,
                                    ),
                                    width=40,
                                    alignment=ft.Alignment(0, 0),
                                ),
                                ft.Container(
                                    content=icono_simple(ft.Icons.ADD, tamanio=16, color=COLORES["texto_principal"]),
                                    width=32,
                                    height=32,
                                    bgcolor=COLORES["superficie"],
                                    border_radius=BORDES["sm"],
                                    alignment=ft.Alignment(0, 0),
                                    ink=True,
                                    on_click=_on_aumentar,
                                ),
                            ],
                            spacing=ESPACIADOS["xs"],
                        ),
                    ],
                    spacing=0,
                    expand=True,
                ),
                ft.Column(
                    controls=[
                        texto_estilo(
                            item["subtotal_formateado"],
                            tamanio=14,
                            peso=ft.FontWeight.BOLD,
                            color=COLORES["acento_dorado"],
                            alineacion=ft.TextAlign.END,
                        ),
                        ft.Container(
                            content=icono_simple(ft.Icons.DELETE_OUTLINE, tamanio=18, color=COLORES["texto_tenue"]),
                            width=36,
                            height=36,
                            bgcolor=COLORES["superficie"],
                            border_radius=BORDES["sm"],
                            alignment=ft.Alignment(0, 0),
                            ink=True,
                            on_click=lambda e: on_eliminar(item["id"]),
                            tooltip="Eliminar",
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.END,
                    spacing=ESPACIADOS["xs"],
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.START,
        ),
        padding=ESPACIADOS["md"],
        bgcolor=COLORES["superficie"],
        border_radius=BORDES["lg"],
        border=borde_todos(1, COLORES["borde_sutil"]),
    )


def crear_panel_carrito(
    page: ft.Page,
    on_cart_change=None,
    on_open_cart=None,
    on_close_cart=None,
):
    carrito_ref = ft.Ref[ft.Column]()
    total_ref = ft.Ref[ft.Text]()
    contador_ref = ft.Ref[ft.Text]()

    def _actualizar_vista(actualizar_pagina: bool = True):
        data = ver_carrito(page)
        items = data["items"]
        carrito_ref.current.controls.clear()
        if not items:
            carrito_ref.current.controls.append(
                ft.Container(
                    content=ft.Column(
                        controls=[
                            icono_simple(ft.Icons.SHOPPING_CART_OUTLINED, tamanio=48, color=COLORES["texto_tenue"]),
                            ft.Container(height=ESPACIADOS["md"]),
                            texto_estilo(
                                "Tu carrito está vacío",
                                tamanio=18,
                                peso=ft.FontWeight.W_500,
                                color=COLORES["texto_secundario"],
                                alineacion=ft.TextAlign.CENTER
                            ),
                            ft.Container(height=ESPACIADOS["sm"]),
                            texto_estilo(
                                "Agrega productos para comenzar tu compra.",
                                tamanio=14,
                                color=COLORES["texto_tenue"],
                                alineacion=ft.TextAlign.CENTER
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=0,
                    ),
                    alignment=ft.Alignment(0, 0),
                    padding=ESPACIADOS["xxx"],
                    expand=True,
                )
            )
        else:
            for item in items:
                carrito_ref.current.controls.append(
                    crear_item_carrito(
                        item,
                        on_cantidad_cambio=_on_cantidad_cambio,
                        on_eliminar=_on_eliminar
                    )
                )
        total_ref.current.value = data["total"]
        contador_ref.current.value = str(data["contador"])
        if on_cart_change:
            on_cart_change(data["contador"])
        if actualizar_pagina:
            page.update()

    def _mostrar_error(mensaje: str):
        page.show_dialog(
            ft.SnackBar(
                content=texto_estilo(mensaje, color=COLORES["texto_principal"]),
                bgcolor=COLORES["acento_dorado_oscuro"],
                duration=3000,
            )
        )

    def _on_cantidad_cambio(producto_id: int, cantidad: int):
        resultado = actualizar_cantidad_carrito(page, producto_id, cantidad)
        if resultado.get("ok"):
            _actualizar_vista()
        else:
            _mostrar_error(resultado.get("error", "Error al actualizar cantidad"))

    def _on_eliminar(producto_id: int):
        resultado = eliminar_del_carrito(page, producto_id)
        if resultado.get("ok"):
            _actualizar_vista()
        else:
            _mostrar_error(resultado.get("error", "Error al eliminar"))

    def _on_agregar(producto_id: int):
        resultado = agregar_al_carrito(page, producto_id)
        if resultado.get("ok"):
            _actualizar_vista()
            if on_open_cart:
                on_open_cart()
        else:
            _mostrar_error(resultado.get("error", "Error al agregar al carrito"))

    contenido_carrito = ft.Column(
        ref=carrito_ref,
        controls=[],
        spacing=ESPACIADOS["md"],
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    header_carrito = ft.Row(
        controls=[
            texto_estilo("Carrito de compras", tamanio=20, peso=ft.FontWeight.BOLD, color=COLORES["texto_principal"]),
            ft.Container(expand=True),
            ft.Container(
                content=ft.Text(
                    ref=contador_ref,
                    value="0",
                    size=12,
                    weight=ft.FontWeight.W_600,
                    color=COLORES["fondo_principal"],
                    text_align=ft.TextAlign.CENTER,
                ),
                width=24,
                height=24,
                bgcolor=COLORES["acento_dorado"],
                border_radius=12,
                alignment=ft.Alignment(0, 0),
            ),
            ft.IconButton(
                icon=ft.Icons.CLOSE,
                icon_color=COLORES["texto_secundario"],
                tooltip="Cerrar carrito",
                on_click=lambda e: on_close_cart() if on_close_cart else page.pop_dialog(),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    footer_carrito = ft.Container(
        content=ft.Column(
            controls=[
                ft.Divider(color=COLORES["borde_sutil"], height=1),
                ft.Container(height=ESPACIADOS["sm"]),
                ft.Row(
                    controls=[
                        texto_estilo("Total", tamanio=16, peso=ft.FontWeight.W_600, color=COLORES["texto_secundario"]),
                        ft.Container(expand=True),
                        ft.Text(ref=total_ref, value="$0.00", size=20, weight=ft.FontWeight.BOLD, color=COLORES["acento_dorado"]),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Container(height=ESPACIADOS["md"]),
                ft.Container(
                    content=texto_estilo(
                        "Finalizar compra",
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
                    alignment=ft.Alignment(0, 0),
                    ink=True,
                    on_click=lambda e: _mostrar_error("Checkout no implementado en esta etapa"),
                ),
            ],
            spacing=0,
        ),
        padding=ESPACIADOS["md"],
    )

    panel_carrito = ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(
                    content=header_carrito,
                    padding=ESPACIADOS["md"],
                    border=ft.Border(bottom=ft.BorderSide(1, COLORES["borde_sutil"])),
                ),
                ft.Container(
                    content=contenido_carrito,
                    expand=True,
                    padding=ESPACIADOS["md"],
                ),
                footer_carrito,
            ],
            spacing=0,
        ),
        width=400,
        height=540,
        bgcolor=COLORES["fondo_secundario"],
        border_radius=BORDES["xl"],
        border=borde_todos(1, COLORES["borde_sutil"]),
    )

    _actualizar_vista(actualizar_pagina=False)
    return panel_carrito, _on_agregar


def crear_dialog_carrito(page: ft.Page, on_cart_change=None):
    dialog_holder = {"dlg": None}

    def _abrir():
        dlg = dialog_holder["dlg"]
        if dlg is not None and not dlg.open:
            page.show_dialog(dlg)

    def _cerrar():
        dlg = dialog_holder["dlg"]
        if dlg is not None and dlg.open:
            page.pop_dialog()

    panel, on_agregar = crear_panel_carrito(
        page,
        on_cart_change=on_cart_change,
        on_open_cart=_abrir,
        on_close_cart=_cerrar,
    )
    dialog_carrito = ft.AlertDialog(
        content=panel,
        content_padding=0,
        modal=True,
        bgcolor=COLORES["fondo_secundario"],
        on_dismiss=lambda e: None,
    )
    dialog_holder["dlg"] = dialog_carrito
    return dialog_carrito, on_agregar


# ============================================================
# PÁGINA COMPLETA
# ============================================================

def crear_pagina(page: ft.Page) -> ft.Column:
    pagina_ref = ft.Ref[ft.Column]()
    badge_container_ref = ft.Ref[ft.Container]()
    badge_text_ref = ft.Ref[ft.Text]()

    def _actualizar_badge_header(nuevo_contador: int):
        if badge_text_ref.current is not None:
            badge_text_ref.current.value = str(nuevo_contador) if nuevo_contador <= 99 else "99+"
        if badge_container_ref.current is not None:
            badge_container_ref.current.visible = nuevo_contador > 0

    dialog_carrito, on_agregar = crear_dialog_carrito(
        page,
        on_cart_change=_actualizar_badge_header,
    )

    def _abrir_carrito(e):
        if not dialog_carrito.open:
            page.show_dialog(dialog_carrito)

    async def _ir_a_todos(e):
        if pagina_ref.current is not None:
            await pagina_ref.current.scroll_to(
                scroll_key=ft.ScrollKey("todos_los_productos"),
                duration=500,
            )

    data_carrito = ver_carrito(page)
    contador_inicial = data_carrito["contador"]

    return ft.Column(
        ref=pagina_ref,
        controls=[
            crear_header(
                on_cart_click=_abrir_carrito,
                cart_count=contador_inicial,
                badge_container_ref=badge_container_ref,
                badge_text_ref=badge_text_ref,
            ),
            crear_hero(),
            crear_categorias(),
            ft.Container(
                content=contenedor_principal(
                    ft.Row(
                        controls=[
                            crear_promo_izquierda(),
                            ft.Container(width=ESPACIADOS["md"]),
                            ft.Container(
                                content=crear_productos(
                                    on_add_to_cart=on_agregar,
                                    on_view_all=_ir_a_todos,
                                ),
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
            crear_todos_los_productos(on_add_to_cart=on_agregar),
            crear_footer(),
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
    )


# ============================================================
# EXPORTACIÓN
# ============================================================

def obtener_productos() -> list[dict]:
    return [
        {
            "id": 1,
            "nombre": "MacBook Air M3",
            "descripcion": 'Chip M3 · 13.6" · 8GB RAM',
            "precio": "$999.00",
            "color": "#F0F0F0",
            "imagen": IMAGENES["macbook_air_m3"]
        },
        {
            "id": 2,
            "nombre": "iPhone 16 Pro",
            "descripcion": 'A18 Pro · 6.3" · 128GB',
            "precio": "$1,199.00",
            "color": "#F0F0F0",
            "imagen": IMAGENES["iphone_16_pro"]
        },
        {
            "id": 3,
            "nombre": "AirPods Pro 2",
            "descripcion": "Cancelación activa · USB-C",
            "precio": "$249.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 4,
            "nombre": "Apple Watch S10",
            "descripcion": "GPS · 46mm · Titanio",
            "precio": "$399.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 5,
            "nombre": "iPad Pro M4",
            "descripcion": 'Chip M4 · 13" · 256GB',
            "precio": "$1,299.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 6,
            "nombre": "Samsung Galaxy S24 Ultra",
            "descripcion": "Snapdragon 8 Gen 3 · 512GB",
            "precio": "$1,399.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 7,
            "nombre": "Sony WH-1000XM5",
            "descripcion": "Cancelación ruido · 30h batería",
            "precio": "$399.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 8,
            "nombre": "Nintendo Switch OLED",
            "descripcion": "7\" OLED · 64GB · Blanca",
            "precio": "$349.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 9,
            "nombre": "Dyson V15 Detect",
            "descripcion": "Láser detecta polvo · 60min",
            "precio": "$749.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 10,
            "nombre": "LG C4 OLED 65\"",
            "descripcion": "4K 144Hz · G-Sync · webOS",
            "precio": "$2,499.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 11,
            "nombre": "DJI Mini 4 Pro",
            "descripcion": "4K 60fps · Evita obstáculos",
            "precio": "$759.00",
            "color": "#F0F0F0",
            "imagen": None
        },
        {
            "id": 12,
            "nombre": "Kindle Paperwhite",
            "descripcion": "7\" · 300ppi · 16GB · Luz cálida",
            "precio": "$159.00",
            "color": "#F0F0F0",
            "imagen": None
        },
    ]


__all__ = [
    "crear_pagina",
    "obtener_productos",
    "crear_header",
    "crear_panel_carrito",
    "crear_dialog_carrito",
    "COLORES",
    "ESPACIADOS",
    "BORDES",
    "ANCHO_MAXIMO"
]
