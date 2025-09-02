import flet as ft

class Layout(ft.Row):
    def __init__(self, app, page: ft.Page):
        super().__init__()
        self.page: ft.Page = page

        self.menu_button = ft.IconButton(
            icon = ft.Icons.MENU,
            selected=False,
            on_click= self.toggle_menu
        )
        self.menu_state_opened = ft.Column( # Menu with the full elements
            visible=False,
            height=self.page.height,
            alignment=ft.MainAxisAlignment.START,
            controls=[
                ft.Container(
                    margin = 5,
                    padding = 5,
                    border_radius = 5,
                    content = ft.Text(value="Menu"),
                    # on_click=self.set_all_fabrics
                )
            ],
        )
        self.menu_state_closed = ft.Column( # Thin bar with icons representing the full elements
            visible=True,
            height=self.page.height,
            alignment=ft.MainAxisAlignment.START,
            controls=[

            ],            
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

        self._menu_button_col: ft.Control = self.menu_button_col
        self._menu_state_opened: ft.Control = self.menu_state_opened
        self._menu_state_closed: ft.Control = self.menu_state_closed
        self._activity_col: ft.Control = self.activity_col
        self.tight = True
        self.controls = [self.open_menu,self.close_menu, self.menu_button_col_f,self.activity_col_f]
    
    @property
    def open_menu(self):
        return self._menu_state_opened
    @property 
    def close_menu(self):
        return self._menu_state_closed
    @property
    def activity_col_f(self):
        return self._activity_col
    @property
    def menu_button_col_f(self):
        return self.menu_button_col

    @activity_col_f.setter
    def set_all_fabrics(self,view):
        self._activity_col = view
        self.controls[-1] = self._activity_col
        self.page.update()

    def toggle_menu(self,e):
        self.menu_state_opened.visible = not self.menu_state_opened.visible
        self.menu_state_closed.visible = not self.menu_state_closed.visible
        self.page.update() 