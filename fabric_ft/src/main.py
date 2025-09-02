import flet as ft
import fabricV2
import layoutV3
import json
import os

Text_pt = {
    "main":{
        "PopupMenu":{
            "item":["Logout","Config"]
            },
        "Dropdown":{
            "sort":{"label":"Ordenar por","options":["Nome","Cor","m^2"]}
        },
        "Text":{
            "buttons":["Adicionar tecido à coleção","Adicionar tecido ao projeto","Salvar","Add projeto",],
            "hints":["Escolha um nome para o novo projeto",]
            },
        "AlertDialog":{
            "title":["Novo Projeto","Adicionar tecido ao projeto","Deletar tecido","Remover tecido do projeto"],
            "content_hint":[
                "Nome do projeto",
                "Tem certeza que deseja adicionar este tecido ao projeto?","Tem certeza que deseja deletar este tecido?",
                "Tem certeza que deseja remover este tecido deste projeto?"
            ],
            "actions":["Salvar","Cancelar","Deletar","Cancelar",],
        },
        "default_fabric":{"name":"Tecido","color":"Cor","qty":"0","img_address":"../assets/default.jpg","loc":0},
    },
    "fabric":{
        "TextField":{
            "hinttext":["Nome para o tecido", "Cor do tecido", "m^2"]
        },
        "Dropdown":{
            "loc_dd":{
                "label":"Local de armazenamento",
                "options":["Não definido", "Estante 1", "Estante 2", "Estante 3"]
            }
        },
        "IconButton":{
            "tooltip":["Adicionar/remover dos favoritos","Deletar tecido","Editar tecido","Remover tecido do pojeto"],
        },
        "ElevatedButton":{
            "text":["Salvar",]
        },
        "TextButton":{
            "text":["Cancelar",]
        },
    },
    "layout":{
        "nav_rail":{
            "destination":{"label":["Todos tecidos","Favoritos"]},
        }
    }
}

if "session_fab.json" in os.listdir():
    with open("session_fab.json","r") as f:
        Session_fab = json.load(f)
        print(Session_fab)
else:
    Session_fab = {
        "id_counter":0,
        "all":{},
        "favorites":{},
        "projects":{}
    }



class FSapp(layoutV3.Layout):
    def __init__(self, page:ft.Page):
        super().__init__(self, page, Text_pt["layout"])
        self.favorites = Session_fab["favorites"]
        self.page.window.prevent_close = True
        self.page:ft.Page = page
        self.appbar_elements=[
            ft.PopupMenuItem(text=f"{Text_pt["main"]["PopupMenu"]["item"][0]}",),
            ft.PopupMenuItem(),
            ft.PopupMenuItem(text=f"{Text_pt["main"]["PopupMenu"]["item"][1]}",),
        ]
        self.appbar = ft.AppBar(
            leading=ft.Icon(ft.Icons.SHELVES,size=32),
            title=ft.Text("Fabric"),
            center_title=True,
            bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
            actions=[
                ft.Container(
                    content=ft.PopupMenuButton(items=self.appbar_elements),
                    margin=ft.margin.only(left=50,right=25)
                ),
                ft.IconButton(
                    icon=ft.Icons.CLOSE,
                    on_click=self.close_app,
                    tooltip="Close app"
                )
            ]
        )
        self.page.appbar = self.appbar
        self.nav_rail_menu.leading = ft.TextButton(text=f"{Text_pt['main']["Text"]["buttons"][3]}",on_click=self.add_project)
        self.add_fabric = ft.FloatingActionButton(
            icon=ft.Icons.ADD,
            bgcolor=ft.Colors.PRIMARY,
            on_click=self.add_fabric_click
        )
        self.sort_dd = ft.Dropdown(
            label=f"{Text_pt["main"]["Dropdown"]["sort"]["label"]}",
            options=[ft.DropdownOption(option) for option in Text_pt["main"]["Dropdown"]["sort"]["options"]],
            value=Text_pt["main"]["Dropdown"]["sort"]["options"][0],
            on_change=self.sort_changed,
            width=200,
        )
        self.file_picker = ft.FilePicker()
        self.all_facric_images = ft.Row(
            height=self.page.height - 100, # type: ignore
            wrap=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=12,
            controls=[]
        )
        self.activity_col.controls[0].controls.append(self.sort_dd) # type: ignore
        self.activity_col.controls[0].controls.append(self.add_fabric) # type: ignore


    def build_fabric_list(self, target):
        self.activity_col.controls[2].controls.clear() # type: ignore
        if target == 0:
            for fab in Session_fab["all"]: # fab is the fabric id
                fabric = fabricV2.Fabric(self, self.page, Text_pt["fabric"], int(fab.replace("id","")), precrafted=Session_fab["all"][fab] if fab in Session_fab["all"] else None)
                self.activity_col.controls[2].controls.append(fabric) # type: ignore
        elif target == 1:
            for fab in Session_fab["favorites"]:
                fabric = fabricV2.Fabric(self, self.page, Text_pt["fabric"], int(fab.replace("id","")), precrafted=Session_fab["favorites"][fab] if fab in Session_fab["favorites"] else None)
                self.activity_col.controls[2].controls.append(fabric) # type: ignore
        else:
            project_names = list(Session_fab["projects"].keys())
            if target-2 < len(project_names):
                project = project_names[target-2]
                for fab in Session_fab["projects"][project]:
                    fabric = fabricV2.Fabric(self, self.page, Text_pt["fabric"], int(fab.replace("id","")), precrafted=Session_fab["projects"][project][fab] if fab in Session_fab["projects"][project] else None)
                    self.activity_col.controls[2].controls.append(fabric) # type: ignore
        self.page.update()

    def add_fabric_click(self,e):
        if self.nav_rail_menu.selected_index==0:
            Session_fab["all"][f"id{Session_fab["id_counter"]+1}"] = {
                "name":"",
                "color":"",
                "qty":"",
                "img_address":"",
                "loc":0,
                "is_favorite":False
                }
            Session_fab["id_counter"] += 1
        elif self.nav_rail_menu.selected_index==1:
            temp = {}
            for fab in Session_fab["all"]:
                self.all_facric_images.controls.append(
                    ft.Container(
                        margin=10,
                        padding=10,
                        border=ft.border.all(1, ft.Colors.BLACK12),
                        border_radius=ft.border_radius.all(10),
                        content=ft.Column(
                            controls=[
                                ft.Image(
                                    src=Session_fab["all"][fab]["img_address"],
                                    width=150,
                                    height=150,
                                    fit=ft.ImageFit.COVER,
                                    border_radius=ft.border_radius.all(10),
                                    tooltip=Session_fab["all"][fab]["name"]
                                )
                            ]
                        ),
                        on_click=lambda e, fab=fab: temp.update({fab:Session_fab["all"][fab]}),
                    )
                )
            def close_dlg(e):
                if temp:
                    for fid in temp:
                        Session_fab["favorites"][fid] = temp[fid]
                        Session_fab["all"][fid]["is_favorite"] = True
                self.all_facric_images.controls.clear()
                temp.clear()
                self.page.close(dialog)
                self.build_fabric_list(self.nav_rail_menu.selected_index)
                self.page.update()
            dialog = ft.AlertDialog(
                title=ft.Text(f"{Text_pt["main"]["AlertDialog"]["title"][1]}"),
                content=self.all_facric_images,
                actions=[
                    ft.ElevatedButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][0]}",
                        on_click=close_dlg,
                    ),
                    
                    ft.TextButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][1]}",
                        on_click=close_dlg,
                    )
                ],
                actions_alignment=ft.MainAxisAlignment.END,
            )
            self.page.open(dialog)
            self.page.update()
        else:
            temp = {}
            for fab in Session_fab["all"]:
                self.all_facric_images.controls.append(
                    ft.Container(
                        margin=10,
                        padding=10,
                        border=ft.border.all(1, ft.Colors.BLACK12),
                        border_radius=ft.border_radius.all(10),
                        content=ft.Column(
                            controls=[
                                ft.Image(
                                    src=Session_fab["all"][fab]["img_address"],
                                    width=150,
                                    height=150,
                                    fit=ft.ImageFit.COVER,
                                    border_radius=ft.border_radius.all(10),
                                    tooltip=Session_fab["all"][fab]["name"]
                                )
                            ]
                        ),
                        on_click=lambda e, fab=fab: temp.update({fab:Session_fab["all"][fab]}),
                    )
                )
            def close_dlg(e):
                if temp:
                    project_names = list(Session_fab["projects"].keys())
                    project = project_names[self.nav_rail_menu.selected_index-2]
                    for fid in temp:
                        Session_fab["projects"][project][fid] = temp[fid]
                self.all_facric_images.controls.clear()
                temp.clear()
                self.page.close(dialog)
                self.build_fabric_list(self.nav_rail_menu.selected_index)
                self.page.update()
            dialog = ft.AlertDialog(
                title=ft.Text(f"{Text_pt["main"]["AlertDialog"]["title"][1]}"),
                content=self.all_facric_images,
                actions=[
                    ft.ElevatedButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][0]}",
                        on_click=close_dlg,
                    ),
                    
                    ft.TextButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][1]}",
                        on_click=close_dlg,
                    )
                ],
                actions_alignment=ft.MainAxisAlignment.END,
            )
            self.page.open(dialog)
            self.page.update()
        self.build_fabric_list(self.nav_rail_menu.selected_index)
    
    def update_fabric(self,e):
        Session_fab["all"][f"id{e.control.data[0]}"]["name"]=f"{e.control.data[1]}",
        Session_fab["all"][f"id{e.control.data[0]}"]["color"]=e.control.data[2],
        Session_fab["all"][f"id{e.control.data[0]}"]["qty"]=e.control.data[3],
        Session_fab["all"][f"id{e.control.data[0]}"]["img_address"]=e.control.data[4],
        Session_fab["all"][f"id{e.control.data[0]}"]["loc"]=Text_pt["fabric"]["Dropdown"]["loc_dd"]["options"].index(e.control.data[5]) if e.control.data[5] in Text_pt["fabric"]["Dropdown"]["loc_dd"]["options"] else 0
        char = list(Session_fab["all"][f"id{e.control.data[0]}"].keys())
        for elem in char:
            if isinstance(Session_fab["all"][f"id{e.control.data[0]}"][elem],tuple):
                Session_fab["all"][f"id{e.control.data[0]}"][elem] = Session_fab["all"][f"id{e.control.data[0]}"][elem][0]
        self.page.update()

    def favorite_fabric(self,e):
        fid = f"id{e.control.data}"
        if fid in Session_fab["all"]:
            if fid not in Session_fab["favorites"]:
                Session_fab["all"][fid]["is_favorite"] = True
                Session_fab["favorites"][fid] = Session_fab["all"][fid]
            else:
                Session_fab["all"][fid]["is_favorite"] = False
                del Session_fab["favorites"][fid]
        elif fid in Session_fab["favorites"]:
            Session_fab["favorites"][fid]["is_favorite"] = False
            del Session_fab["favorites"][fid]
        self.build_fabric_list(self.nav_rail_menu.selected_index)

    def sort_changed(self,e):
        sort_by = e.control.value
        if self.nav_rail_menu.selected_index==0:
            if sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][0]:
                Session_fab["all"] = dict(sorted(Session_fab["all"].items(), key=lambda item: item[1]["name"]))
            elif sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][1]:
                Session_fab["all"] = dict(sorted(Session_fab["all"].items(), key=lambda item: item[1]["color"]))
            elif sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][2]:
                Session_fab["all"] = dict(sorted(Session_fab["all"].items(), key=lambda item: float(item[1]["qty"]) if item[1]["qty"].replace('.','',1).isdigit() else 0))
        elif self.nav_rail_menu.selected_index==1:
            if sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][0]:
                Session_fab["favorites"] = dict(sorted(Session_fab["favorites"].items(), key=lambda item: item[1]["name"]))
            elif sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][1]:
                Session_fab["favorites"] = dict(sorted(Session_fab["favorites"].items(), key=lambda item: item[1]["color"]))
            elif sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][2]:
                Session_fab["favorites"] = dict(sorted(Session_fab["favorites"].items(), key=lambda item: float(item[1]["qty"]) if item[1]["qty"].replace('.','',1).isdigit() else 0))
        else:
            project_names = list(Session_fab["projects"].keys())
            if self.nav_rail_menu.selected_index-2 < len(project_names):
                project = project_names[self.nav_rail_menu.selected_index-2]
                if sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][0]:
                    Session_fab["projects"][project] = dict(sorted(Session_fab["projects"][project].items(), key=lambda item: item[1]["name"]))
                elif sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][1]:
                    Session_fab["projects"][project] = dict(sorted(Session_fab["projects"][project].items(), key=lambda item: item[1]["color"]))
                elif sort_by == Text_pt["main"]["Dropdown"]["sort"]["options"][2]:
                    Session_fab["projects"][project] = dict(sorted(Session_fab["projects"][project].items(), key=lambda item: float(item[1]["qty"]) if item[1]["qty"].replace('.','',1).isdigit() else 0))
        self.build_fabric_list(self.nav_rail_menu.selected_index)

    def delete_fabric(self,e):
        if self.nav_rail_menu.selected_index <2:
            def close_delete_dialog(e):
                fid = f"id{e.control.data}"
                if fid in Session_fab["all"]:
                    del Session_fab["all"][fid]
                if fid in Session_fab["favorites"]:
                    del Session_fab["favorites"][fid]
                for project in Session_fab["projects"]:
                    if fid in Session_fab["projects"][project]:
                        del Session_fab["projects"][project][fid]
                self.build_fabric_list(self.nav_rail_menu.selected_index)
                self.page.close(dialog)
                self.page.update()
            dialog = ft.AlertDialog(
                title=ft.Text(f"{Text_pt["main"]["AlertDialog"]["title"][2]}"),
                content=ft.Text(f"{Text_pt["main"]["AlertDialog"]["content_hint"][2]}"),
                actions=[
                    ft.ElevatedButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][2]}",
                        on_click=close_delete_dialog,
                        data=e.control.data
                    ),
                    
                    ft.TextButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][3]}",
                        on_click=close_delete_dialog,
                        data=None
                    )
                ],
                actions_alignment=ft.MainAxisAlignment.END,
            )
            self.page.open(dialog)
            self.page.update()
        else:
            def close_delete_dialog(e):
                fid = f"id{e.control.data}"
                for project in Session_fab["projects"]:
                    if fid in Session_fab["projects"][project]:
                        del Session_fab["projects"][project][fid]
                self.build_fabric_list(self.nav_rail_menu.selected_index)
                self.page.close(dialog)
                self.page.update()
            dialog = ft.AlertDialog(
                title=ft.Text(f"{Text_pt["main"]["AlertDialog"]["title"][3]}"),
                content=ft.Text(f"{Text_pt["main"]["AlertDialog"]["content_hint"][3]}"),
                actions=[
                    ft.ElevatedButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][2]}",
                        on_click=close_delete_dialog,
                        data=e.control.data
                    ),
                    
                    ft.TextButton(
                        text=f"{Text_pt["main"]["AlertDialog"]["actions"][3]}",
                        on_click=close_delete_dialog,
                        data=None
                    )
                ],
                actions_alignment=ft.MainAxisAlignment.END,
            )
            self.page.open(dialog)
            self.page.update()

    def add_project(self,e):
        def close_newproject_dialog(e):
            if e.control.data[0] and dialog.content.value!="": # type: ignore
                Session_fab["projects"][f"{dialog.content.value}"] = {} # type: ignore
                self.nav_rail_menu_dest.append(
                    ft.NavigationRailDestination(
                        icon=ft.Icons.FOLDER_OPEN,
                        selected_icon=ft.Icons.FOLDER,
                        label=f"{dialog.content.value}", # type: ignore
                    )
                )
            self.page.close(dialog)
            self.page.update()
        dialog = ft.AlertDialog(
            title=ft.Text(f"{Text_pt["main"]["AlertDialog"]["title"][0]}"),
            content=ft.TextField(hint_text=f"{Text_pt["main"]["AlertDialog"]["content_hint"][0]}", max_length=50),
            actions=[
                ft.ElevatedButton(
                    text=f"{Text_pt["main"]["AlertDialog"]["actions"][0]}",
                    on_click=close_newproject_dialog,
                    data=[True] 
                ),
                
                ft.TextButton(
                    text=f"{Text_pt["main"]["AlertDialog"]["actions"][1]}",
                    on_click=close_newproject_dialog,
                    data=[False]
                )
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self.page.open(dialog)
        self.page.update()

    def initialize(self):
        for project in Session_fab["projects"]:
            self.nav_rail_menu_dest.append(
                ft.NavigationRailDestination(
                    icon=ft.Icons.FOLDER_OPEN,
                    selected_icon=ft.Icons.FOLDER,
                    label=f"{project}",
                )
            )
        self.build_fabric_list(0)
        self.page.update()

    def close_app(self,e):
        with open("session_fab.json","w+") as f:
            json.dump(Session_fab,f)
        self.page.window.destroy()



if __name__ == "__main__":
    def main(page):
        page.title = "Fabric"
        page.theme = ft.Theme(color_scheme_seed=ft.Colors.DEEP_PURPLE)
        page.scroll = ft.ScrollMode.ADAPTIVE
        page.horizontal_alingment = ft.CrossAxisAlignment.CENTER
        app = FSapp(page)
        app.initialize()
        page.add(app)
        page.update()
    ft.app(main)