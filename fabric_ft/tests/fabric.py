import flet as ft
from typing import Optional

# Text_lang = {
#     "hint_text":["Nome para o tecido", "Cor do tecido", "m^2"],
#     "storage_options":["Não definido", "Estante 1", "Estante 2", "Estante 3"],
#     "label":["Local de armazenamento",],
# }




class Fabric(ft.Container): # TODO add undefined state to variables so the sort dont get messed up with fabrics that havent been set
                            # TODO add type check to image so it can accept any type of image file
    def __init__(self, page:ft.Page, Text_lang:dict, id_num: int, precrafted:Optional[dict]=None):
        super().__init__()
        self.Text = Text_lang
        self.page: ft.Page = page
        self.id_num = id_num
        if isinstance(precrafted,dict) and len(precrafted)>0:
            self.precraft = precrafted
            self.name = ft.TextField(value=f"{self.precraft["name"]} {id_num}",hint_text=f"{self.Text["textfield"]["hinttext"][0]}", max_length=350) 
            self.color = ft.TextField(value=f"{self.precraft["color"]}",hint_text=f"{self.Text["textfield"]["hinttext"][1]}", max_length=350) 
            self.qty = ft.TextField(value=f"{self.precraft["qty"]}",hint_text=f"{self.Text["textfield"]["hinttext"][2]}", max_length=350, input_filter=ft.NumbersOnlyInputFilter())
            # self.image_picker = ft.FilePicker()
            self.image_picker = ft.Image(src="../assets/caveira.jpg",height=250,width=150)
            self.location = ft.Dropdown(
                editable= True,
                label=f"{self.Text["dropdown"]["loc_dd"]["label"]}",
                options=[ft.DropdownOption(option) for option in self.Text["dropdown"]["loc_dd"]["options"]],
                value= self.Text["dropdown"]["loc_dd"]["options"][self.precraft["loc"]],
                menu_height=200,
                menu_width=300,
                on_change=self.dd_changed_loc
            )
            self.display_name = ft.Text(value=f"{self.precraft["name"]} {id_num}",size=23)
            self.display_color = ft.Text(value=f"{self.precraft["color"]}")
            self.display_qty = ft.Text(value=f"{self.precraft["qty"]}")
            self.display_location = ft.Text(value=f"{self.Text["dropdown"]["loc_dd"]["options"][self.precraft["loc"]]}")
            self.display_fimage = ft.Image(src="../assets/caveira.jpg",height=250,width=150)
        else:
            self.name = ft.TextField(value="",hint_text=f"{self.Text["textfield"]["hinttext"][0]}", max_length=350) 
            self.color = ft.TextField(value="",hint_text=f"{self.Text["textfield"]["hinttext"][1]}", max_length=350) 
            self.qty = ft.TextField(value="",hint_text=f"{self.Text["textfield"]["hinttext"][2]}", max_length=350, input_filter=ft.NumbersOnlyInputFilter())
            # self.image_picker = ft.FilePicker()
            self.image_picker = ft.Image(src="../assets/caveira.jpg",height=250,width=150)
            self.location = ft.Dropdown(
                editable= True,
                label=f"{self.Text["dropdown"]["loc_dd"]["label"]}",
                options=[ft.DropdownOption(option) for option in self.Text["dropdown"]["loc_dd"]["options"]],
                value=self.Text["dropdown"]["loc_dd"]["options"][0],
                menu_height=200,
                menu_width=300,
                on_change=self.dd_changed_loc
            )
            self.display_name = ft.Text(value="",size=23)
            self.display_color = ft.Text(value="")
            self.display_qty = ft.Text(value="")
            self.display_location = ft.Text(value="")
            self.display_fimage = ft.Image(src="../assets/caveira.jpg",height=250,width=150)
        self.elements = ft.Column( 
                controls=[
                self.display_name,
                self.display_fimage,
                self.display_color,
                self.display_location,
                self.display_qty,
            ]
        )
        self.edit_elements = ft.Column(
            controls=[
                self.name,
                self.image_picker,
                self.color,
                self.location,
                self.qty,
            ]
        )
        self.tight = True
        self.border_radius = 5
        self.bgcolor = ft.Colors.ON_PRIMARY
        self.padding = ft.padding.all(12)
        self.on_click = self.card_clicked
        self.content = self.elements

        
    def dd_changed_loc(self,e):
        if e.control.value:
            self.location.value = e.control.value
        else:
            self.location.value = None
        self.page.update()

    def card_clicked(self,e):
        def close_diag(e):
            # for i, elem in enumerate(self.elements.controls):
            #     self.elements.controls[i].value = self.edit_elements.controls[i].value #type: ignore
            self.elements.controls[0].value = self.edit_elements.controls[0].value #type: ignore
            self.elements.controls[1] = ft.Image(src="../assets/caveira.jpg",height=250,width=150) #type: ignore
            self.elements.controls[2].value = self.edit_elements.controls[2].value # type: ignore
            self.elements.controls[3].value = self.edit_elements.controls[3].value #type: ignore
            self.elements.controls[4].value = self.edit_elements.controls[4].value #type: ignore
            temp = {
                "name":f"{self.edit_elements.controls[0].value}",#type: ignore
                "color":f"{self.edit_elements.controls[2].value}",#type: ignore
                "qty":f"{self.edit_elements.controls[4].value}",#type: ignore
                "img_address":f"{self.edit_elements.controls[1].src}",#type: ignore
                "loc":f"{self.edit_elements.controls[3].value}"#type: ignore
            }
            self.page.close(dialog)
            self.page.update()
        dialog = ft.AlertDialog(
            content=ft.Column(
                height=650,
                controls=[
                    self.edit_elements,
                    ft.OutlinedButton(
                        text="Save",
                        on_click=close_diag
                    )
                ]
            )
        )
        self.page.open(dialog)
        self.page.update()


