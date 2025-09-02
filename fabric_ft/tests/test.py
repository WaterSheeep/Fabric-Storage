import flet as ft
import fabric
import layoutV3
import fabric_page
import json

Text_pt = {
    "main":{
        "menu":["Logout","Config"],
        "dd_opt":[["Nome","Cor","Quantidade",],],
        "dd_lbl":["Ordenar por:"], 
        "button_text":["Adicionar tecido à coleção","Adicionar tecido ao projeto","Salvar","Criar nova coleção"],
        "hint_text": ["Escolha um nome para o novo projeto",],
        "default_fabric":{"name":"Tecido","color":"Cor","qty":"0","img_address":"../assets/default.jpg","loc":0},
    },
    "fabric":{
        "hint_text":["Nome para o tecido", "Cor do tecido", "m^2"],
        "storage_options":["Não definido", "Estante 1", "Estante 2", "Estante 3"],
        "label":["Local de armazenamento",],
    },
    "layout":{
        "label":["Todos tecidos","Favoritos"],
    }
}
# "fabric id" : [fname:str from ft.text , fcolor:str from ft.text, qty: number str from ft.text, fimage_address: str]
Session_fab = {
    "reference":{"id1":{"name":"name1","color":"color1","qty":"qty1","img_address":"img_address1","loc":1}},
    "all":{}
}



class FSapp(layoutV3.Layout):
    def __init__(self, page:ft.Page):
        super().__init__(self, page, Text_pt["layout"])
        self.page: ft.Page = page


        # Appbar start
        self.logout_button = ft.PopupMenuItem(text=f"{Text_pt["main"]['menu'][0]}",)
        self.appbar_items = [
            self.logout_button,
            ft.PopupMenuItem(),
            ft.PopupMenuItem(text=f"{Text_pt["main"]['menu'][1]}")
        ]
        self.appbar = ft.AppBar(
            leading=ft.Icon(ft.Icons.SHELVES,size=32),
            title=ft.Text(value="FSapp",size=32, text_align=ft.TextAlign.START),
            center_title=False,
            toolbar_height=40,
            actions=[
                ft.Container(
                    content=ft.PopupMenuButton(items=self.appbar_items),
                    margin=ft.margin.only(left=50,right=25)
                )
            ]
        )
        self.page.appbar = self.appbar
        # Appbar end

        # New project vars start
        self.new_project_name = ft.TextField(value="",hint_text=Text_pt["main"]["hint_text"][0])
        # New project vars end

        self.sort = ft.Dropdown(
            editable= True,
            label=f"{Text_pt["main"]['dd_lbl'][0]}",
            options=[ft.DropdownOption(option) for option in Text_pt["main"]["dd_opt"][0]],
            value=Text_pt["main"]["dd_opt"][0][0],
            menu_height=150,
            menu_width=300,
            on_change=self.dd_changed_sort
        )
        self.add_fabric_button = ft.IconButton(
            icon=ft.Icons.ADD,
            on_click=self.add_fabric
        )
        self.add_project_button = ft.TextButton(
            text=f"{Text_pt["main"]['button_text'][3]}",
            on_click=self.add_project
        )
        self.activity_col.controls[0].controls.append(self.sort) #type: ignore
        self.activity_col.controls[0].controls.append(self.add_fabric_button) #type: ignore
        self.nav_rail_menu.leading = self.add_project_button



    def initialize(self):
        with open("../assets/data.json","r") as f:
            data = json.load(f)
        if data.strip()!="":
            for elem in data:
                print("potato")  

    def close(self):

        pass
    
    def dd_changed_sort(self,e):
        if e.data == "Nome" and len(self.activity_col.controls[2].controls)>=2: #type: ignore
            self.activity_col.controls[2].controls.sort(key=lambda x: x.display_name.value) #type: ignore
        if e.data == "Cor" and len(self.activity_col.controls[2].controls)>=2: #type: ignore
            self.activity_col.controls[2].controls.sort(key=lambda x: x.display_color.value) #type: ignore
        if e.data == "Quantidade" and len(self.activity_col.controls[2].controls)>=2: #type: ignore
            self.activity_col.controls[2].controls.sort(key=lambda x: x.display_qty.value, reverse=True) #type: ignore
        self.page.update()
    
    def add_fabric(self,e): # save new fabric to memory
        new_fabric = fabric.Fabric(self.page, Text_pt["fabric"], self.del_fabric, Text_pt['main']["default_fabric"], len(Session_fab["all"])+1, self.update_session_memory)
        fabric_col = ft.Column(
            height=720,
            controls=[
                ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.STAR,
                            on_click=self.favorite_fabric
                            ),
                        ft.IconButton(
                            icon=ft.Icons.DELETE,
                            on_click=self.del_fabric,
                            data=f"{new_fabric.id_num}",
                            tooltip=f"{new_fabric.id_num}"
                            )
                        ]
                ),
                new_fabric
            ]
        )
        self.activity_col.controls[2].controls.append(fabric_col) #type: ignore
        Session_fab["all"][f"id{len(Session_fab["all"])+1}"] = Text_pt['main']["default_fabric"]
        print(Session_fab)
        self.page.update()

    def del_fabric(self, e):
        print(e.control)
        del(Session_fab["all"][f"id{int(e.control.data)}"])
        # self.activity_col.controls[2].controls.remove()
        print(Session_fab["all"])
        self.page.update()
    
    def favorite_fabric(self,e):
        pass

    def update_session_memory(self, id:str, values:dict):
        Session_fab[f"{id}"] = values

    def add_project(self,c):
        def close_newproject_dialog(e):
            self.nav_rail_menu_dest.append(ft.NavigationRailDestination(
                    icon=ft.Icons.BUILD,
                    selected_icon=ft.Icons.BUILD_OUTLINED,
                    label=f"{self.new_project_name.value}"
                )
            )
            self.new_project_name.value = ""
            self.page.close(dialog)
            self.page.update()
        dialog = ft.AlertDialog(
            content=ft.Column(
                height=300,
                controls=[
                    self.new_project_name,
                    ft.TextButton(text=f"{Text_pt["main"]['button_text'][2]}",on_click=close_newproject_dialog)
                ]
            )
        )
        self.page.open(dialog)
        self.page.update()

    def change_actv(self,content:list):
        self.activity_col.controls[1].controls.clear() # type: ignore
        for elem in content:
            print(elem.value)
            self.activity_col.controls[1].controls.append(elem) # type: ignore
        self.page.update()

if __name__ == "__main__":
    def main(page):
        page.title = "Fabric"
        page.theme = ft.Theme(color_scheme_seed=ft.Colors.DEEP_PURPLE)
        page.scroll = ft.ScrollMode.ADAPTIVE
        page.horizontal_alingment = ft.CrossAxisAlignment.CENTER
        app = FSapp(page)
        page.add(app)
        page.update()
    ft.app(main)