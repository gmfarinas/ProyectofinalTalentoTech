import funciones_sql
from rich.console import Console
from rich.table import Table

def encontrar_producto(criterio,valor,productos):
     """Devuelve los productos encontrados segun un criterio (nombre, categoria o precio) mediante una lista. Si es por nombre, tambien devuelve el indice"""
     resultados=[]
     if criterio=="nombre":
        for i, producto in enumerate (productos):
            if producto[0]==valor:
                resultados.append(producto)
                resultados.append(i)
     if criterio=="categoría":
         for producto in productos:
             if producto[1]==valor:
                resultados.append(producto)
     if criterio=="precio":
         for producto in productos:
             if producto[2]>=valor:
                 resultados.append(producto)
     return resultados

def validar_usuario(usuario,contraseña,intentos_maximo):

    """Valida el usuario y contraseña para poder ingresar al sistema"""
    intentos=0
    while intentos<intentos_maximo :
        usuario_ingresado=input("Por favor, ingrese un nombre de usuario: ").strip()
        contraseña_ingresada=input("Por favor, ingrese una contraseña: ").strip()
        if usuario_ingresado==usuario and contraseña_ingresada==contraseña:
            print("Ha ingresado correctamente.\n")
            return True
        print("Los datos ingresados son inválidos.\n")
        intentos+=1
    return False

def validar_ingreso(ingreso, ids_validos):
    """Valida el ingreso del usuario para eliminar un producto"""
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
        nombre=input("Debe ingresar un nombre válido: ").lower().strip()
    # INGRESAR DESCRIPCION
    descripcion=input("Ingrese una descripcion del producto: ").lower().strip()
    while descripcion=="":
        descripcion=input("Debe ingresar una descripcion valida: ").lower().strip()
    # INGRESAR CATEGORIA
    categoria=input(f"Ingrese la categoria del producto {categorias}: ").lower().strip()
    while categoria=="" or categoria not in categorias:
        categoria=input("Debe ingresar una categoría váxsida: ").lower().strip()    
    # INGRESAR PRECIO
    precio=input("Ingrese el precio del producto: ")
    while not precio.isdigit():
        precio=input("Debe ingresar un valor numérico válido: ")
    # INGRESAR CANTIDAD
    cantidad=input("Ingrese la cantidad del producto: ")
    while not cantidad.isdigit():
        cantidad=input("Debe ingresar un valor numérico valido: ")
    precio=int(precio)
    cantidad=int(cantidad)
    funciones_sql.agregar_registro(nombre,descripcion,categoria,cantidad,precio)
    print(f"Se ha agregado correctamente el producto '{nombre}', categoría '{categoria}' y precio ${precio} a la lista de productos.\n")

def buscar_producto(categorias):
    """Permite buscar productos por id, nombre o categoría """
    while True:
        opcion= input("""Seleccione un criterio de búsqueda:
        1 - Por ID
        2 - Por nombre
        3 - Por categoria
        4 - Volver al menú anterior \n\n""")
        if opcion=="1":
            id_a_buscar=input("Ingrese un ID numérico a buscar: ")
            while id_a_buscar=="" or (not id_a_buscar.isdigit()):
                id_a_buscar=input("Debe ingresar un id válido: ")
            id_a_buscar=int(id_a_buscar)
            producto_encontrado=funciones_sql.buscar_registro_id(id_a_buscar)
            if producto_encontrado:
                listar_productos([producto_encontrado])
            else:
                print("El producto no existe")
        elif opcion=="2":
            nombre_a_buscar=input("Ingrese un nomnre a buscar: ")
            while nombre_a_buscar=="":
                nombre_a_buscar=input("Debe ingresar un nombre válido: ")
            productos_encontrados=funciones_sql.buscar_registro_nombre(nombre_a_buscar)
            print(f"Se han encontrado {len(productos_encontrados)} productos que contienen '{nombre_a_buscar}': \n")
            listar_productos(productos_encontrados)
        elif opcion=="3":
            categoria_a_buscar=input(f"Ingrese una categoría válida {categorias}: ").lower().strip()
            while categoria_a_buscar=="" or categoria_a_buscar not in categorias:
                    categoria_a_buscar=input("Debe ingresar una categoría válida: ") 
            productos_encontrados=funciones_sql.buscar_registro_categoria(categoria_a_buscar)
            print(f"Se han encontrado {len(productos_encontrados)} productos de la categoría '{categoria_a_buscar}': \n")
            listar_productos(productos_encontrados)
        elif opcion=="4":
            print("Volviendo al menú anterior...\n")
            break

def eliminar_producto():
      """Elimina un producto de la lista de productos"""
      productos=funciones_sql.obtener_registros()
      if len(productos)==0:
          print("No hay productos para mostrar\n")
      else:
        listar_productos(productos)
        ids_validos= [producto[0] for producto in productos]
        eleccion=input("Elegir un ID de producto para eliminar: ")
        validacion=validar_ingreso(eleccion,ids_validos)
        while not validacion:
            eleccion=input("Debe ingresar un id valido: ")
            validacion=validar_ingreso(eleccion,ids_validos)
        eleccion=int(eleccion)
        producto_elegido=funciones_sql.buscar_registro_id(eleccion)
        confirmacion=input(f"Está apunto de eliminar el producto '{producto_elegido[1]}' de la categoría '{producto_elegido[3]}', desea confirmar? (s/n): ").lower()
        while not (confirmacion=="s") and (not confirmacion=="n"):
            confirmacion=input("Debe ingresar una opción válida: ")
        if confirmacion=="s":
            funciones_sql.eliminar_registro(eleccion)
            print(f"El producto '{producto_elegido[1]}' ha sido borrado con éxito")
        else:
            print(f"No se ha borrado el producto '{producto_elegido[1]}' de la lista de productos\n")

def eliminar_todos_productos(productos):
    if len(productos)==0:
        print("No hay productos para mostrar.\n")
    else:
        eliminar=input("Confirma que desea eliminar todos los productos de la base de datos? (s/n) \n").lower().strip()
        while eliminar!="s" and eliminar!="n":
            eliminar=input("Debe ingresar una opción válida \n").lower().strip()
        if eliminar=="s":
            print(f"Se han eliminado {len(productos)} productos de la lista\n")
            funciones_sql.eliminar_todos_registros()
        else:
            print("No se han eliminado los productos de la lista\n")

def listar_productos(listado):
      """Muestra todos los productos de una lista recibida en formato de tabla"""
      if len(listado)==0:
          print("No hay productos para mostrar.\n")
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
    productos=funciones_sql.obtener_registros()
    listar_productos(productos)
    if len(productos)==0:
        print("No hay productos para mostrar\n")
    else: 
       ids_validos= [producto[0] for producto in productos]
       eleccion=input("Elegir un ID de producto para actualizar: ")
       validacion=validar_ingreso(eleccion,ids_validos)
       while not validacion:
            eleccion=input("Debe ingresar un ID valido: ")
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
                    while nuevo_nombre=="":
                        nuevo_nombre=input("Debe ingresar un nombre válido: ").lower().strip()
                    print(f"Se ha modificado el nombre '{producto_elegido[1]}' por '{nuevo_nombre}' ")
                    funciones_sql.actualizar_registro_nombre(id,nuevo_nombre)
                    listar_productos(funciones_sql.obtener_registros())
                    break
                elif opcion=="2":
                    nueva_descripcion=input("Ingrese una nueva descripcion del producto: ").lower().strip()
                    while nueva_descripcion=="":
                        nueva_descripcion=input("Debe ingresar una descripcion válida: ").lower().strip()
                    print(f"Se ha modificado la descripcion de '{producto_elegido[1]}///{producto_elegido[2]}' por '{nueva_descripcion}' ")
                    funciones_sql.actualizar_registro_descripcion(id,nueva_descripcion)
                    listar_productos(funciones_sql.obtener_registros())   
                    break
                elif opcion=="3":
                    nueva_cantidad=input("Ingrese la nueva cantidad del producto: ")
                    while not nueva_cantidad.isdigit():
                        nueva_cantidad=input("Debe ingresar un valor numérico válido: ")
                    nueva_cantidad=int(nueva_cantidad)
                    print(f"Se ha modificado la cantidad de '{producto_elegido[1]}///{producto_elegido[4]}' por '{nueva_cantidad}' ")
                    funciones_sql.actualizar_registro_cantidad(id,nueva_cantidad)
                    listar_productos(funciones_sql.obtener_registros())   
                    break
                elif opcion=="4":
                    nuevo_precio=input("Ingrese el nuevo precio del producto: ")
                    while not nuevo_precio.isdigit():
                        nuevo_precio=input("Debe ingresar un valor numérico válido: ")
                    nuevo_precio=int(nuevo_precio)
                    print(f"Se ha modificado el precio de '{producto_elegido[1]}///${producto_elegido[5]}' por '${nuevo_precio}' ")
                    funciones_sql.actualizar_registro_precio(id,nuevo_precio)
                    listar_productos(funciones_sql.obtener_registros())   
                    break
                elif opcion=="5":
                    nueva_categoria=input(f"Ingrese la nueva categoria del producto {categorias}: ").lower().strip()
                    while nueva_categoria=="" or nueva_categoria not in categorias:
                        nueva_categoria=input("Debe ingresar una categoría váxsida: ").lower().strip()
                    print(f"Se ha modificado la categoria de '{producto_elegido[1]}///{producto_elegido[3]}' por '{nueva_categoria}' ")
                    funciones_sql.actualizar_registro_categoria(id,nueva_categoria)
                    listar_productos(funciones_sql.obtener_registros())   
                    break   
                elif opcion=="6":
                    print("Volviendo al menú anterior...\n")
                    break
                    