import flet as ft

class Layout(ft.Row):
    def __init__(self, app, page:ft.Page, Text_lang:dict):
        super().__init__()
        self.page: ft.Page = page
        self.app = app
        self.Text = Text_lang
        self.nav_rail_menu_dest = [
            ft.NavigationRailDestination(
                icon=ft.Icons.ALL_INBOX,
                selected_icon=ft.Icons.ALL_INBOX_OUTLINED,
                label=f"{self.Text["nav_rail"]["destination"]["label"][0]}"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.STAR_BORDER,
                selected_icon=ft.Icons.STAR_BORDER_OUTLINED,
                label=f"{self.Text["nav_rail"]["destination"]["label"][1]}"
            )
        ]
        self.nav_rail_menu = ft.NavigationRail(
            extended=False,
            label_type=ft.NavigationRailLabelType.NONE,
            selected_index=0,
            height=self.page.height,
            destinations=self.nav_rail_menu_dest,
            on_change= self.nav_rail_change
        )
        self.menu_button = ft.IconButton(
            icon = ft.Icons.MENU,
            selected=False,
            on_click= self.toggle_menu
        )
        self.menu_button_col = ft.Column(
            height=self.page.height,
            controls=[self.menu_button]
        )
        self.activity_col = ft.Column(
            height=self.page.height,
            alignment=ft.MainAxisAlignment.START,
            controls=[
                ft.Row( 
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    height=35,
                    controls=[]
                ),
                ft.Divider(),
                ft.Row(
                    alignment=ft.MainAxisAlignment.START,
                    wrap=True,
                    spacing=50,
                    controls=[]
                )
            ]
        )

        self._nav_rail_menu: ft.Control = self.nav_rail_menu
        self._menu_button_col: ft.Control = self.menu_button_col
        self._activity_col: ft.Control = self.activity_col

        self.controls = [self.nav_rail_menu_f,self.menu_button_f,self.actv_col]

    def toggle_menu(self,e):
        self.nav_rail_menu.extended = not self.nav_rail_menu.extended
        self.page.update()

    @property
    def actv_col(self):
        return self._activity_col
    
    @property
    def nav_rail_menu_f(self):
        return self._nav_rail_menu
    
    @property  
    def menu_button_f(self):
        return self._menu_button_col
    
    def nav_rail_change(self,e):
        self.app.build_fabric_list(e.control.selected_index)
        self.page.update()
