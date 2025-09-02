import flet as ft
import layout as layout

class App(layout.Layout):
    def __init__(self, page:ft.Page):
        super().__init__(page)
        self.activity_col.controls.append(ft.Text(value="View 1"))
        self.nav_rail_menu.leading = ft.TextButton(text="change",on_click=self.change)
        self.to_be = ft.Column(
            height=self.page.height,
            alignment=ft.MainAxisAlignment.START,
            controls=[
                ft.Text(value="View 2")
            ]
        )
        self.page.update()

    
    def change(self,e):
        self.set_all_fabric_view(self.to_be)
        self.page.update()
if __name__ == "__main__":
    def main(page):
        page.title = "Fabric"
        page.theme = ft.Theme(color_scheme_seed=ft.Colors.DEEP_PURPLE)
        page.scroll = ft.ScrollMode.ADAPTIVE
        page.horizontal_alingment = ft.CrossAxisAlignment.CENTER
        app = App(page)
        page.add(app)
        page.update()
    ft.app(main)