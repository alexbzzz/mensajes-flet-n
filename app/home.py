import flet as ft
from app.services.transacciones_api_productos import list_products

def main(page: ft.Page):
    page.title = "Gestión de Productos - Inventario"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    # Título de la aplicación
    titulo = ft.Text("Lista de Productos desde la API", size=30, weight=ft.FontWeight.BOLD)
    
    # Contenedor para mostrar los productos
    lista_vistas = ft.ListView(expand=1, spacing=10, padding=20)

    def cargar_productos(e=None):
        lista_vistas.controls.clear()
        try:
            # Llamamos a la función que programamos en el paso 9
            datos = list_products()
            # Si la API devuelve el formato {'items': [...], 'total': X}
            productos = datos.get("items", [])
            
            if not productos:
                lista_vistas.controls.append(ft.Text("No hay productos disponibles."))
            else:
                for prod in productos:
                    lista_vistas.controls.append(
                        ft.ListTile(
                            leading=ft.Icon(ft.icons.SHOPPING_BAG),
                            title=ft.Text(prod.get("name", "Sin nombre")),
                            subtitle=ft.Text(f"Precio: ${prod.get('price', 0)}"),
                        )
                    )
        except Exception as ex:
            lista_vistas.controls.append(ft.Text(f"Error al conectar: {ex}", color="red"))
        
        page.update()

    # Botón para refrescar la lista
    btn_refrescar = ft.ElevatedButton("Cargar Productos", icon=ft.icons.REFRESH, on_click=cargar_productos)

    page.add(
        titulo,
        btn_refrescar,
        ft.Divider(),
        lista_vistas
    )

    # Cargar automáticamente al abrir
    cargar_productos()

if __name__ == "__main__":
    ft.app(target=main)