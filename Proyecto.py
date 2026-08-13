import os
import flet as ft

def buscar_url_con_ia(query: str) -> str:
    q = query.lower().strip()
    if "farmacity" in q:
        return "https://www.farmacity.com"
    elif "microsoft" in q or "store" in q:
        return "https://www.microsoft.com/es-ar/store/top-apps/games/pc"
    elif "mercadolibre" in q:
        return "https://www.mercadolibre.com.ar"
    return f"https://www.google.com/search?q={q.replace(' ', '+')}"

def main(page: ft.Page):
    page.title = "Rastreador de Anomalías - Multiplataforma"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.window_min_width = 350
    page.window_min_height = 600
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 16

    lista_links = ft.ListView(expand=1, spacing=10, padding=5, auto_scroll=True)
    
    input_link = ft.TextField(
        label="Pegar enlace directamente",
        border_radius=10,
        expand=True,
        text_size=13,
        dense=True
    )

    input_prompt_ia = ft.TextField(
        hint_text="Ej: 'dame la URL de Farmacity'",
        border_radius=8,
        text_size=12,
        dense=True,
        expand=True
    )

    url_generada_text = ft.Text("", size=11, color="amber", italic=True)

    def mostrar_alerta(mensaje):
        snack = ft.SnackBar(content=ft.Text(mensaje))
        page.overlay.append(snack)
        snack.open = True
        page.update()

    def consultar_ia(e):
        if not input_prompt_ia.value:
            return
        url_resultado = buscar_url_con_ia(input_prompt_ia.value)
        url_generada_text.value = url_resultado
        btn_copiar_a_input.visible = True
        page.update()

    def enviar_al_rastreador(e):
        if url_generada_text.value:
            agregar_enlace_a_lista(url_generada_text.value)
            input_prompt_ia.value = ""
            url_generada_text.value = ""
            btn_copiar_a_input.visible = False
            mostrar_alerta("¡URL agregada al rastreador!")
            page.update()

    btn_copiar_a_input = ft.ElevatedButton(
        content=ft.Text("Usar URL", color="black", size=12),
        visible=False,
        on_click=enviar_al_rastreador,
        bgcolor="amber"
    )

    ai_container = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("✨ Buscador IA de URLs", size=13, weight=ft.FontWeight.BOLD, color="amber")
            ], spacing=5),
            ft.Row([
                input_prompt_ia,
                ft.ElevatedButton(
                    content=ft.Text("Preguntar", size=12),
                    on_click=consultar_ia
                )
            ], spacing=5),
            ft.Row([
                url_generada_text,
                btn_copiar_a_input
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        ], spacing=8),
        padding=12,
        bgcolor="#222222",
        border_radius=10,
        visible=False
    )

    def toggle_ai_box(e):
        ai_container.visible = not ai_container.visible
        page.update()

    btn_ai_toggle = ft.ElevatedButton(
        content=ft.Text("✨ Asistente IA", color="amber", size=12),
        on_click=toggle_ai_box
    )

    def agregar_enlace_a_lista(url):
        item_card = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text("🛡️", size=14),
                    ft.Text(url, weight=ft.FontWeight.BOLD, size=12, overflow=ft.TextOverflow.ELLIPSIS, expand=True),
                    ft.ElevatedButton(
                        content=ft.Text("❌", size=10),
                        on_click=lambda e: eliminar_item(item_card),
                        bgcolor="#332222",
                        color="red"
                    )
                ]),
                ft.Row([
                    ft.Text("Estado: Monitoreando...", size=11, color="grey"),
                    ft.Text("Activo", size=11, color="green")
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
            ], spacing=4),
            padding=12,
            bgcolor="#1a1a1a",
            border_radius=8
        )
        lista_links.controls.append(item_card)
        page.update()

    def eliminar_item(widget):
        lista_links.controls.remove(widget)
        page.update()

    def agregar_link_manual(e):
        if input_link.value:
            agregar_enlace_a_lista(input_link.value)
            input_link.value = ""
            page.update()

    btn_agregar = ft.ElevatedButton(
        content=ft.Text("Vigilar", size=12),
        on_click=agregar_link_manual
    )

    page.add(
        ft.Row([
            ft.Text("Rastreador de Anomalías", size=18, weight=ft.FontWeight.BOLD, expand=True),
            btn_ai_toggle
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ai_container,
        ft.Divider(height=10, color="transparent"),
        ft.Row([input_link, btn_agregar], spacing=10),
        ft.Divider(height=12, color="transparent"),
        ft.Text("Links bajo vigilancia activa:", size=13, weight=ft.FontWeight.W_500, color="grey"),
        lista_links
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8550))
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=int(os.environ.get("PORT", 8501)), host="0.0.0.0")
