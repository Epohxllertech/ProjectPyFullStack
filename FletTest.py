import flet as ft

def main(page: ft.Page):
   page.bgcolor = ft.Colors.BLACK

   layout = ft.Container(
        width=900,
        height=200,
        margin=ft.margin.all(30),
        shadow=ft.BoxShadow(blur_radius=300, color=ft.Colors.CYAN),
        
   )
   page.add(layout)          
    
if __name__ == "__main__":  
    ft.run(main)