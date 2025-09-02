import flet as ft
from typing import Optional
import os

class Fabric(ft.Column):
    # TODO add undefined state to variables so the sort dont get messed up with fabrics that havent been set
    def __init__(self, app, page:ft.Page, Text_lang:dict, id_num: int, precrafted:Optional[dict]=None):
        super().__init__()
        self.Text = Text_lang
        self.app = app
        self.page: ft.Page = page
        self.id_num = id_num
        self.is_favorite = False
        self.file_picker = ft.FilePicker(on_result=self.on_file_picker_result)
        self.page.overlay.append(self.file_picker)
        if precrafted and isinstance(precrafted,dict) and len(precrafted)>0:
            self.precraft = precrafted
            self.is_favorite = self.precraft.get("is_favorite",False)
            self.name = ft.TextField(value=f"{self.precraft["name"]} ",hint_text=f"{self.Text["TextField"]["hinttext"][0]}", max_length=350)
            self.color = ft.TextField(value=f"{self.precraft["color"]}",hint_text=f"{self.Text["TextField"]["hinttext"][1]}", max_length=350)
            self.qty = ft.TextField(value=f"{self.precraft["qty"]}",hint_text=f"{self.Text["TextField"]["hinttext"][2]}", max_length=350, input_filter=ft.NumbersOnlyInputFilter())
            self.image_address = self.precraft.get("img_address","")
            self.image = ft.Container(
                content=ft.Icon(ft.Icons.ADD_A_PHOTO, size=50, color=ft.colors.GREY),
                width=150, height=250,
                on_click=lambda e: self.file_picker.pick_files(allow_multiple=False),
            )
            self.location = ft.Dropdown(
                editable= True,
                label=f"{self.Text["Dropdown"]["loc_dd"]["label"]}",
                options=[ft.DropdownOption(option) for option in self.Text["Dropdown"]["loc_dd"]["options"]],
                value= self.Text["Dropdown"]["loc_dd"]["options"][self.precraft.get("loc",0)],
                menu_height=200,
                menu_width=300,
                on_change=self.dd_changed_loc
            )
            self.display_name = ft.Text(value=f"Nome: {self.precraft["name"]} ",size=25)
            self.display_color = ft.Text(value=f"Cor: {self.precraft["color"]}",size=16)
            self.display_qty = ft.Text(value=f"Quant.: {self.precraft["qty"]}m^2",size=16)
            self.display_location = ft.Text(value=f"Local: {self.Text["Dropdown"]["loc_dd"]["options"][self.precraft.get("loc",0)]}",size=16)
            self.display_image = ft.Image(src=self.image_address if self.image_address else "../assets/default.jpg",height=250,width=150)
        self.fabric_container = ft.Container(
            padding=10,
            margin=10,
            border_radius=10,
            bgcolor=ft.colors.SURFACE_VARIANT,
            border=ft.border.all(1,ft.colors.GREY),
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.IconButton(
                                icon=ft.Icons.STAR if self.is_favorite else ft.Icons.STAR_BORDER,
                                on_click=self.app.favorite_fabric,
                                data=f"{self.id_num}",
                                tooltip=f"{self.Text["IconButton"]["tooltip"][0]}"
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                on_click=self.app.delete_fabric,
                                data=f"{self.id_num}",
                                tooltip=f"{self.Text["IconButton"]["tooltip"][1]}" if self.app.nav_rail_menu.selected_index<2 else f"{self.Text["IconButton"]["tooltip"][3]}"
                            ),
                            ft.IconButton(
                                icon=ft.Icons.EDIT,
                                on_click=self.edit_fabric,
                                tooltip=f"{self.Text["IconButton"]["tooltip"][2]}"
                            )
                        ]
                    ),
                    self.display_name,
                    self.display_image,
                    self.display_color,
                    self.display_location,
                    self.display_qty
                ]
            )
        )
        self.height = 600
        self.width = 250
        self.controls = [self.fabric_container]
        

    def dd_changed_loc(self,e):
        self.display_location.value = e.control.value
        self.page.update()

    def on_file_picker_result(self,e):
        if e.files and os.path.isfile(e.files[0].path):
            self.image_address = e.files[0].path
            self.page.update()

    def edit_fabric(self,e):
        def save_edit(e):
            self.display_name.value = self.name.value
            self.display_color.value = self.color.value
            self.display_qty.value = self.qty.value
            self.display_location.value = self.location.value
            self.display_image.src = self.image_address if self.image_address else "../assets/default.jpg"
            e.control.data = (self.id_num, self.name.value, self.color.value, self.qty.value, self.image_address, self.location.value)
            self.app.update_fabric(e)
            self.page.close(dialog)
            self.page.update()

        def cancel_edit(e):
            self.page.close(dialog)
            self.page.update()

        dialog = ft.AlertDialog(
            content=ft.Column(
                height=500,
                controls=[
                    self.name,
                    self.image, 
                    self.color,
                    self.location,
                    self.qty
                ]
            ),
            actions=[
                ft.TextButton(
                    text=f"{self.Text["TextButton"]["text"][0]}",
                    on_click=cancel_edit
                ),
                ft.ElevatedButton(
                    text=f"{self.Text["ElevatedButton"]["text"][0]}",
                    on_click=save_edit,
                )
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self.page.open(dialog)
        self.page.update()