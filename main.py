import asyncio
import os
import flet as ft


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")


def obtener_ruta_asset(nombre_base, extensiones):
    """Devuelve el nombre exacto del archivo existente dentro de assets."""
    for ext in extensiones:
        nombre_archivo = f"{nombre_base}.{ext}"
        if os.path.exists(os.path.join(ASSETS_DIR, nombre_archivo)):
            return nombre_archivo
    return f"{nombre_base}.{extensiones[0]}"


def main(page: ft.Page):
    # --- 1. Configuración Global Multiplataforma (Escritorio y Móvil) ---
    page.title = "Geo-Hábitat Perú"
    page.bgcolor = "#08121E"
    page.padding = 0
    page.theme_mode = ft.ThemeMode.DARK

    archivo_fondo = obtener_ruta_asset("fondo", ["jpg", "jpeg", "png"])
    archivo_logo = obtener_ruta_asset("logo", ["png", "jpg", "jpeg"])

    # --- 2. Fondo Topográfico Horizontal a Pantalla Completa ---
    fondo_pantalla = ft.Image(
        src=archivo_fondo,
        fit=ft.BoxFit.COVER,
        left=0,
        top=0,
        right=0,
        bottom=0,
    )

    # --- 3. Logotipo PNG con Dinámica Descendente -> Ascendente y Escalado ---
    logo_img = ft.Image(
        src=archivo_logo,
        width=430,
        fit=ft.BoxFit.CONTAIN,
    )

    logo = ft.Container(
        content=logo_img,
        opacity=0.0,
        scale=0.12,
        offset=ft.Offset(0, 1.45),
        animate_opacity=ft.Animation(1100, ft.AnimationCurve.EASE_OUT),
        animate_scale=ft.Animation(1350, ft.AnimationCurve.EASE_OUT_CUBIC),
        animate_offset=ft.Animation(1350, ft.AnimationCurve.EASE_OUT_CUBIC),
    )

    # --- 4. Indicador de Carga ("Cargando aplicación..." + Barra Turquesa) ---
    texto_cargando = ft.Text(
        "Cargando aplicación...",
        size=14,
        color="#E2E8F0",
        weight=ft.FontWeight.W_400,
    )

    relleno_barra = ft.Container(
        width=0,
        height=14,
        bgcolor="#00D2E6",
        border_radius=10,
        animate=ft.Animation(120, ft.AnimationCurve.LINEAR),
    )

    barra_turquesa = ft.Container(
        width=260,
        height=18,
        padding=2,
        border=ft.Border.all(1.5, "#00D2E6"),
        border_radius=12,
        bgcolor="#0A1929",
        alignment=ft.Alignment.CENTER_LEFT,
        content=relleno_barra,
    )

    bloque_carga = ft.Column(
        controls=[texto_cargando, barra_turquesa],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=10,
        opacity=0.0,
        animate_opacity=400,
    )

    # --- 5. Botón COMENZAR (Reemplaza a la barra al finalizar) ---
    def al_presionar_comenzar(e):
        page.snack_bar = ft.SnackBar(
            content=ft.Text("Iniciando Geo-Hábitat Perú..."),
            bgcolor="#0F2942",
        )
        page.snack_bar.open = True
        page.update()

    boton_comenzar = ft.Container(
        content=ft.Text(
            "COMENZAR",
            size=16,
            weight=ft.FontWeight.BOLD,
            color="#FFFFFF",
        ),
        width=220,
        height=48,
        bgcolor="#00B4D8",
        border_radius=12,
        alignment=ft.Alignment.CENTER,
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=18,
            color="#6600D2E6",
            offset=ft.Offset(0, 2),
        ),
        ink=True,
        on_click=al_presionar_comenzar,
    )

    zona_intercambio = ft.Container(
        content=bloque_carga,
        height=70,
        alignment=ft.Alignment.CENTER,
    )

    # --- 6. Pie de Página Estático ---
    footer = ft.Container(
        content=ft.Text(
            "Versión 1.0   |   © 2026",
            size=12,
            color="#94A3B8",
        ),
        padding=ft.Padding.only(bottom=20),
        alignment=ft.Alignment.CENTER,
    )

    # --- 7. Estructura Central Adaptable ---
    contenido_central = ft.Container(
        width=540,
        padding=ft.Padding.symmetric(horizontal=20),
        content=ft.Column(
            controls=[
                logo,
                ft.Container(height=32),
                zona_intercambio,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )

    capa_interfaz = ft.Column(
        expand=True,
        controls=[
            ft.Container(
                expand=True,
                alignment=ft.Alignment.CENTER,
                content=contenido_central,
            ),
            footer,
        ],
    )

    pantalla_completa = ft.Stack(
        expand=True,
        controls=[
            fondo_pantalla,
            capa_interfaz,
        ],
    )

    def al_redimensionar(e):
        if page.width and page.width < 520:
            logo_img.width = page.width - 56
        else:
            logo_img.width = 430
        page.update()

    page.on_resize = al_redimensionar
    page.add(pantalla_completa)

    # --- 8. Secuencia Cronológica ---
    async def ejecutar_secuencia():
        await asyncio.sleep(0.55)

        logo.opacity = 1.0
        logo.scale = 1.0
        logo.offset = ft.Offset(0, 0)
        page.update()

        await asyncio.sleep(1.40)

        bloque_carga.opacity = 1.0
        page.update()

        ancho_maximo = 252
        pasos = 24
        for i in range(1, pasos + 1):
            await asyncio.sleep(0.08)
            relleno_barra.width = (ancho_maximo * i) / pasos
            page.update()

        await asyncio.sleep(0.25)

        zona_intercambio.content = boton_comenzar
        page.update()

    page.run_task(ejecutar_secuencia)


if __name__ == "__main__":
    es_nube = "PORT" in os.environ
    puerto = int(os.environ.get("PORT", 8550))
    host = "0.0.0.0" if es_nube else "127.0.0.1"
    ft.run(
        main,
        assets_dir=ASSETS_DIR,
        view=ft.AppView.WEB_BROWSER,
        host=host,
        port=puerto,
    )
