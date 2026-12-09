import funciones
import funciones_sql
import conexion
from colores import VERDE,ROJO


USUARIO= "admin"  # Usuario para ingresar   
CONTRASEÑA="1234" # Cx ontraseña para ingresar        
INTENTOS_LOGIN_PERMITIDOS= 3 #Intentos para el login
CATEGORIAS=["almacen","lacteos","carniceria","verduleria","limpieza"] #Categorís validas

def main():
    usuario_validado= funciones.validar_usuario(USUARIO,CONTRASEÑA,INTENTOS_LOGIN_PERMITIDOS)
    if usuario_validado:
        conexion.crear_tabla()
        while True:
            print("💻 SGP")
            opcion= input("""Bienvenido al sistema de gestion de productos!!! Ingrese una opción para continuar:
            1 - ➕ Nuevo producto
            2 - 🔍 Buscar producto
            3 - ➖ Eliminar producto
            4-  ❌ Eliminar todos los productos
            5 - 📁 Listar productos
            6 - 🔁 Actualizar producto
            7 - 📂 Reporte de stock
            8 - Salir \n\n""")
            if opcion=="1": 
                funciones.agregar_producto(CATEGORIAS) 
            elif opcion == "2": 
                funciones.buscar_producto(CATEGORIAS)
            elif opcion=="3": 
                funciones.eliminar_producto()
            elif opcion=="4": 
                productos_obtenidos=funciones_sql.obtener_registros()
                funciones.eliminar_todos_productos(productos_obtenidos)
            elif opcion=="5": 
                productos_obtenidos=funciones_sql.obtener_registros()
                funciones.listar_productos(productos_obtenidos)
            elif opcion=="6": 
                funciones.actualizar_producto(CATEGORIAS)
            elif opcion=="7":
                funciones.reporte_stock()
            elif opcion=="8":
                print("Gracias por utilizar el programa!\n")
                break
            else:
                print(f"{ROJO}Opción inválida. Por favor, intente nuevamente.\n")
                continue
            
    else:
        print("Ya realizaste muchos intentos, gracias por utilizar el programa.\n")

if __name__ == "__main__":
    main()
