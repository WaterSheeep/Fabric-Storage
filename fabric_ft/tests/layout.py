import flet as ft



class Layout(ft.Row):
    def __init__(self, page:ft.Page):
        super().__init__()
        self.page:ft.Page = page
        self.nav_rail_menu_dest = [
            ft.NavigationRailDestination(
                icon=ft.Icons.ALL_OUT,
                selected_icon=ft.Icons.ALL_OUT,
                label="All"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.STAR_BORDER,
                selected_icon=ft.Icons.STAR_BORDER_OUTLINED,
                label="Fav"
            )
        ]
        self.nav_rail_menu = ft.NavigationRail(
            extended=False,
            label_type=ft.NavigationRailLabelType.NONE,
            height=self.page.height,
            destinations=self.nav_rail_menu_dest,
            on_change= self.nav_rail_change
        )
        self.all_fabrics_view = ft.Row(
            wrap=True,
            spacing=50,
            controls=[ft.Text("All fabrics")]
        )
        self.activity_col = ft.Column(
            height=self.page.height,
            alignment=ft.MainAxisAlignment.START,
            controls=[
                
            ]
        )

        self._nav_rail_menu: ft.Control = self.nav_rail_menu
        self._activity_col: ft.Control = self.activity_col
        self.controls = [self.nav_rail_menu_f,self.actv_col,]

    
    @property
    def actv_col(self):
        return self._activity_col
    
    @property
    def nav_rail_menu_f(self):
        return self._nav_rail_menu
    
    @actv_col.setter
    def actv_col(self,view):
        print("here")
        self._activity_col = view
        self.controls[-1] = self._activity_col
        self.page.update()


    def set_all_fabric_view(self, element):
        print("here2")
        self.actv_col = element
        self.page.update()

    def nav_rail_change(self,e):
        pass