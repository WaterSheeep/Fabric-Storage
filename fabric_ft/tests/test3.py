import flet as ft
Session_fab = {
    "reference":{"id1":{"name":"name1","color":"color1","qty":"qty1","img_address":"img_address1","loc":1}},
    "id_counter":0,
    "all":{"id1":{"name":"name1","color":"color1","qty":"qty1","img_address":"img_address1","loc":1},
           "id2":{"name":"name1","color":"color1","qty":"qty1","img_address":"img_address1","loc":1},
           "id3":{"name":"name1","color":"color1","qty":"qty1","img_address":"img_address1","loc":1},
           "id4":{"name":"name1","color":"color1","qty":"qty1","img_address":"img_address1","loc":1}},
    "favorites":{},
    "project_id1":{}
}


def main(page):
    all_fabric_list = ft.Column(
        controls = []
    )
    button = ft.ElevatedButton(
        text="Add",
        on_click=open_all_fabrics,
        data=page
    )
    page.add(button)
    

    page.add(all_fabric_list)
def open_all_fabrics(e):
    page:ft.Page = e.control.data
    all_facric_images = ft.Row(
            height=page.height - 100,
            wrap=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=12,
            controls=[]
        )
    for fab in Session_fab["all"]:
        all_facric_images.controls.append(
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
                on_click=lambda e, fab=fab: Session_fab["project_id1"].update({fab:Session_fab["all"][fab]})
            )
        )
        #     ft.Column(
        #         controls=[
        #             ft.Image(
        #                 src=Session_fab["all"][fab]["img_address"],
        #                 width=50,
        #                 height=50,
        #                 fit=ft.ImageFit.COVER,
        #                 border_radius=ft.border_radius.all(10),
        #                 tooltip=Session_fab["all"][fab]["name"]
        #             )
        #         ]
        #     )
        # ) 
    def close_dlg(e):
        page.close(dialog)
        print(Session_fab["project_id1"])
        page.update()
    dialog = ft.AlertDialog(

        title=ft.Text("All fabrics"),
        content=all_facric_images,
        actions=[
            ft.TextButton(
                text="Close",
                on_click=close_dlg
            )
        ]
    )
    page.open(dialog)
    page.update()
ft.app(main)