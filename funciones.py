import funciones_sql
from rich.console import Console
from rich.table import Table
from colores import VERDE,ROJO 

def validar_usuario(usuario,contraseña,intentos_maximo):

    """Valida el usuario y contraseña para poder ingresar al sistema"""
    intentos=0
    while intentos<intentos_maximo :
        usuario_ingresado=input("Por favor, ingrese un nombre de usuario: ").strip()
        contraseña_ingresada=input("Por favor, ingrese una contraseña: ").strip()
        if usuario_ingresado==usuario and contraseña_ingresada==contraseña:
            print(f"{VERDE}Ha ingresado correctamente.\n")
            return True
        print(f"{ROJO}Los datos ingresados son inválidos.\n")
        intentos+=1
    return False

def validar_ingreso(ingreso, ids_validos):
    """Valida el ingreso de ID del usuario para eliminar un producto"""
    if not (ingreso.isdigit()):
        return False
    if (int(ingreso))not in ids_validos:
        return False
    return True

def agregar_producto(categorias):
    """Agrega un producto a la lista de productos si no está. Si está, permite modificarlo"""
    # INGRESAR NOMBRE
    nombre=input("Ingrese el nombre del producto: ").lower().strip()
    while nombre=="":
        nombre=input(f"{ROJO}Debe ingresar un nombre válido: ").lower().strip()
    # INGRESAR DESCRIPCION
    descripcion=input("Ingrese una descripcion del producto: ").lower().strip()
    while descripcion=="":
        descripcion=input(f"{ROJO}Debe ingresar una descripcion valida: ").lower().strip()
    # INGRESAR CATEGORIA
    categoria=input(f"Ingrese la categoria del producto {categorias}: ").lower().strip()
    while categoria=="" or categoria not in categorias:
        categoria=input(f"{ROJO}Debe ingresar una categoría válida: ").lower().strip()    
    # INGRESAR PRECIO
    precio=input("Ingrese el precio del producto: ")
    while not precio.isdigit():
        precio=input(f"{ROJO}Debe ingresar un valor numérico válido: ")
    # INGRESAR CANTIDAD
    cantidad=input("Ingrese la cantidad del producto: ")
    while not cantidad.isdigit():
        cantidad=input(f"{ROJO}Debe ingresar un valor numérico valido: ")
    precio=int(precio)
    cantidad=int(cantidad)
    encontrado=funciones_sql.buscar_id_nombre(nombre)
    if encontrado:
        confirmacion=input(f"El producto '{nombre}' ya se encuentra en la base de datos, desea modificar todos sus datos? (s/n): ").lower().strip()
        while confirmacion not in ("s", "n"):
            confirmacion=input(f"{ROJO}Debe ingresar una opción válida: ").lower().strip()
        if confirmacion=="s":
            funciones_sql.actualizar_registro_nombre(encontrado,nombre)
            funciones_sql.actualizar_registro_descripcion(encontrado,descripcion)
            funciones_sql.actualizar_registro_cantidad(encontrado,cantidad)
            funciones_sql.actualizar_registro_categoria(encontrado,categoria)
            funciones_sql.actualizar_registro_precio(encontrado,precio)
            print(f"{VERDE}El producto '{nombre}' ha sido modificado con éxito")
            return
        else:
            print(f"No se ha modificado el producto '{nombre}' de la lista de productos\n")
            return
    funciones_sql.agregar_registro(nombre,descripcion,categoria,cantidad,precio)
    print(f"{VERDE}Se ha agregado correctamente el producto '{nombre}', categoría '{categoria}' y precio ${precio} a la lista de productos.\n")

def buscar_producto(categorias):
    """Permite buscar productos por id, nombre o categoría """
    while True:
        opcion= input("""🔍 Seleccione un criterio de búsqueda:
        1 - Por ID
        2 - Por nombre
        3 - Por categoria
        4 - Volver al menú anterior \n\n""")
        if opcion=="1":
            id_a_buscar=input("Ingrese un ID numérico a buscar: ")
            while id_a_buscar=="" or (not id_a_buscar.isdigit()):
                id_a_buscar=input(f"{ROJO}Debe ingresar un id válido: ")
            id_a_buscar=int(id_a_buscar)
            producto_encontrado=funciones_sql.buscar_registro_id(id_a_buscar)
            if producto_encontrado:
                listar_productos([producto_encontrado])
            else:
                print(f"{ROJO}El producto no existe")
        elif opcion=="2":
            nombre_a_buscar=input("Ingrese un nombre a buscar: ").lower().strip()
            while nombre_a_buscar=="":
                nombre_a_buscar=input(f"{ROJO}Debe ingresar un nombre válido: ").lower().strip()
            productos_encontrados=funciones_sql.buscar_registros_nombre(nombre_a_buscar)
            print(f"{VERDE}Se han encontrado {len(productos_encontrados)} productos que contienen '{nombre_a_buscar}': \n")
            listar_productos(productos_encontrados)
        elif opcion=="3":
            categoria_a_buscar=input(f"Ingrese una categoría válida {categorias}: ").lower().strip()
            while categoria_a_buscar=="" or categoria_a_buscar not in categorias:
                    categoria_a_buscar=input(f"{ROJO}Debe ingresar una categoría válida: ").lower().strip() 
            productos_encontrados=funciones_sql.buscar_registro_categoria(categoria_a_buscar)
            print(f"{VERDE}Se han encontrado {len(productos_encontrados)} productos de la categoría '{categoria_a_buscar}': \n")
            listar_productos(productos_encontrados)
        elif opcion=="4":
            print("Volviendo al menú anterior...\n")
            break
        else:
            print(f"{ROJO}Opción inválida. Por favor, intente nuevamente.\n")
            continue

def eliminar_producto():
      """Elimina un producto de la base de datos"""
      productos=funciones_sql.obtener_registros()
      if len(productos)==0:
          print("No hay productos para mostrar\n")
      else:
        listar_productos(productos)
        ids_validos= [producto[0] for producto in productos]
        eleccion=input("Elegir un ID de producto para eliminar: ").strip()
        validacion=validar_ingreso(eleccion,ids_validos)
        while not validacion:
            eleccion=input(f"{ROJO}Debe ingresar un id valido: ").strip()
            validacion=validar_ingreso(eleccion,ids_validos)
        eleccion=int(eleccion)
        producto_elegido=funciones_sql.buscar_registro_id(eleccion)
        confirmacion=input(f"Está apunto de eliminar el producto '{producto_elegido[1]}' de la categoría '{producto_elegido[3]}', desea confirmar? (s/n): ").lower().strip()
        while confirmacion not in ("s","n"):
            confirmacion=input(f"{ROJO}Debe ingresar una opción válida: ").lower().strip()
        if confirmacion=="s":
            if funciones_sql.eliminar_registro(eleccion):
                print(f"{VERDE}El producto '{producto_elegido[1]}' ha sido borrado con éxito")
        else:
            print(f"No se ha borrado el producto '{producto_elegido[1]}' de la base de datos\n")

def eliminar_todos_productos(productos):
    """Elimina todos los productos de la base de datos"""
    if len(productos)==0:
        print("No hay productos para mostrar.\n")
    else:
        confirmacion=input("Confirma que desea eliminar todos los productos de la base de datos? (s/n) \n").lower().strip()
        while confirmacion not in ("s","n"):
            confirmacion=input(f"{ROJO}Debe ingresar una opción válida \n").lower().strip()
        if confirmacion=="s":
            print(f"{VERDE}Se han eliminado {len(productos)} productos de la base de datos\n")
            funciones_sql.eliminar_todos_registros()
        else:
            print("No se han eliminado los productos de la base de datos\n")

def listar_productos(listado):
      """Muestra todos los productos de un listado en formato de tabla"""
      if len(listado)==0:
          print("No hay productos para mostrar.\n")
          return
      console = Console()

      tabla = Table(title="Inventario de productos")

      tabla.add_column("ID")
      tabla.add_column("Nombre")
      tabla.add_column("Descripción")
      tabla.add_column("Categoría")
      tabla.add_column("Cantidad")
      tabla.add_column("Precio")

      for producto in listado:
         tabla.add_row(str(producto[0]),producto[1],producto[2],producto[3],str(producto[4]),str(producto[5]))

      console.print(tabla)

def actualizar_producto(categorias):
    """Permite actualizar los datos de un producto específico"""
    productos=funciones_sql.obtener_registros()
    listar_productos(productos)
    if len(productos)==0:
        print("No hay productos para mostrar\n")
    else: 
       ids_validos= [producto[0] for producto in productos]
       eleccion=input("Elegir un ID de producto para actualizar: ")
       validacion=validar_ingreso(eleccion,ids_validos)
       while not validacion:
            eleccion=input(f"{ROJO}Debe ingresar un ID valido: ")
            validacion=validar_ingreso(eleccion,ids_validos)
       id=int(eleccion)
       producto_elegido=funciones_sql.buscar_registro_id(id)
       while True:
                opcion= input("""Seleccione el item a actualizar:
                1 - Actualizar nombre
                2 - Actualizar descripción
                3 - Actualizar cantidad
                4 - Actualizar precio 
                5 - Actualizar categoria
                6 - Volver al menú anterior\n\n""")
                if opcion=="1":
                    nuevo_nombre=input("Ingrese el nuevo nombre del producto: ").lower().strip()
                    nombre_existente=bool(funciones_sql.buscar_registro_nombre_exacto(nuevo_nombre))
                    while nuevo_nombre=="" or nombre_existente:
                        if nombre_existente: print(f"Ya existe un producto con el nombre {nuevo_nombre}. Vuelva a ingresar")
                        nuevo_nombre=input(f"{ROJO}Debe ingresar un nombre válido: ").lower().strip()
                        nombre_existente= bool(funciones_sql.buscar_registro_nombre_exacto(nuevo_nombre))

                    print(f"{VERDE}Se ha modificado el nombre '{producto_elegido[1]}' por '{nuevo_nombre}' ")

                    funciones_sql.actualizar_registro_nombre(id,nuevo_nombre)
                    listar_productos(funciones_sql.obtener_registros())
                    break
                elif opcion=="2":
                    nueva_descripcion=input("Ingrese una nueva descripcion del producto: ").lower().strip()
                    while nueva_descripcion=="":
                        nueva_descripcion=input(f"{ROJO}Debe ingresar una descripcion válida: ").lower().strip()
                    print(f"{VERDE}Se ha modificado la descripcion de '{producto_elegido[1]}///{producto_elegido[2]}' por '{nueva_descripcion}' ")
                    funciones_sql.actualizar_registro_descripcion(id,nueva_descripcion)
                    listar_productos(funciones_sql.obtener_registros())   
                    break
                elif opcion=="3":
                    nueva_cantidad=input("Ingrese la nueva cantidad del producto: ")
                    while not nueva_cantidad.isdigit():
                        nueva_cantidad=input(f"{ROJO}Debe ingresar un valor numérico válido: ")
                    nueva_cantidad=int(nueva_cantidad)
                    print(f"{VERDE}Se ha modificado la cantidad de '{producto_elegido[1]}///{producto_elegido[4]}' por '{nueva_cantidad}' ")
                    funciones_sql.actualizar_registro_cantidad(id,nueva_cantidad)
                    listar_productos(funciones_sql.obtener_registros())   
                    break
                elif opcion=="4":
                    nuevo_precio=input("Ingrese el nuevo precio del producto: ")
                    while not nuevo_precio.isdigit():
                        nuevo_precio=input(f"{ROJO}Debe ingresar un valor numérico válido: ")
                    nuevo_precio=int(nuevo_precio)
                    print(f"{VERDE}Se ha modificado el precio de '{producto_elegido[1]}///${producto_elegido[5]}' por '${nuevo_precio}' ")
                    funciones_sql.actualizar_registro_precio(id,nuevo_precio)
                    listar_productos(funciones_sql.obtener_registros())   
                    break
                elif opcion=="5":
                    nueva_categoria=input(f"Ingrese la nueva categoria del producto {categorias}: ").lower().strip()
                    while nueva_categoria=="" or nueva_categoria not in categorias:
                        nueva_categoria=input(F"{ROJO}Debe ingresar una categoría válida: ").lower().strip()
                    print(f"{VERDE}Se ha modificado la categoria de '{producto_elegido[1]}///{producto_elegido[3]}' por '{nueva_categoria}' ")
                    funciones_sql.actualizar_registro_categoria(id,nueva_categoria)
                    listar_productos(funciones_sql.obtener_registros())   
                    break   
                elif opcion=="6":
                    print("Volviendo al menú anterior...\n")
                    break
                else:
                    print(F"{ROJO}Opción inválida. Por favor, intente nuevamente.\n")
                    continue

def reporte_stock():
    """Muestra un reporte los productos filtrados por una cantidad limite"""
    limite=input("Ingrese un limite entero : ")
    while not limite.isdigit():
        limite=input(F"{ROJO}Debe ingresar un valor numérico valido: ")
    productos=funciones_sql.obtener_registros_stock(limite)
    if not productos: 
        print(f"No hay productos con cantidad igual o inferior a {limite}")
    else:
        print(f"REPORTE DE STOCK. CANTIDAD LIMITE: '{limite}' \n")
        listar_productos(productos)
    