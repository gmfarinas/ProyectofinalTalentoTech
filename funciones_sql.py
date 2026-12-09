from conexion import conectar
import sqlite3

def obtener_registros():
    conexion=conectar()
    productos=[]
    try:
        
        cursor=conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            ORDER BY id ASC
        """)
        productos=cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al obtener los productos: {error}\n")
    finally:
        conexion.close()
    return productos

def buscar_registro_id(id_producto):
    conexion = conectar()
    try:
       
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE id = ?
        """, (id_producto,))

        producto = cursor.fetchone()

    except sqlite3.Error as error:
        print(f"Error al obtener el producto: {error}\n")
        producto = None

    finally:
        conexion.close()

    return producto

def buscar_id_nombre(nombre):
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT id FROM productos
            WHERE nombre = ?
        """, (nombre,))

        resultado = cursor.fetchone()

        if resultado:
            return resultado[0]

        return None

    except sqlite3.Error as error:
        print(f"Error al buscar el producto: {error}")
        return None

    finally:
        conexion.close()

def buscar_registros_nombre(nombre):
    conexion=conectar()
    productos=[]
    try:
        cursor=conexion.cursor()
        cursor.execute("""
        SELECT * FROM productos
        WHERE nombre LIKE ?
        """, (f"%{nombre}%",))

        productos=cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al obtener los productos: {error}\n")
    finally:
        conexion.close()
    return productos

def buscar_registro_nombre_exacto(nombre):
    conexion = conectar()
    producto = None

    try:
        cursor = conexion.cursor()
        cursor.execute("""
        SELECT * FROM productos
        WHERE nombre = ?
        """, (nombre,))

        producto = cursor.fetchone()

    except sqlite3.Error as error:
        print(f"Error al obtener el producto: {error}\n")

    finally:
        conexion.close()

    return producto


def buscar_registro_categoria(categoria):
    conexion=conectar()
    productos=[]
    try:
        cursor=conexion.cursor()
        cursor.execute("""
        SELECT * FROM productos
        WHERE categoria= ?
        """, (categoria,))

        productos=cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al obtener los productos: {error}\n")
    finally:
        conexion.close()
    return productos



def agregar_registro(nombre,descripcion,categoria,cantidad,precio):
    conexion=conectar()
    try:
        
        cursor=conexion.cursor()
        cursor.execute("BEGIN")

        cursor.execute("""
            INSERT INTO productos (nombre,descripcion,categoria,cantidad,precio)
            VALUES (?,?,?,?,?)
        """, (nombre,descripcion,categoria,cantidad,precio))

        conexion.commit()

    except sqlite3.Error  as error:
        conexion.rollback()
        print(f"Error al registrar el producto: {error}\n")
    finally:
        conexion.close()

def eliminar_registro(id):
    conexion=conectar()
    try:
        
        cursor=conexion.cursor()
        cursor.execute("BEGIN")

        cursor.execute("""
            DELETE FROM productos
            WHERE id= ?
        """,(id,))

        conexion.commit()
        return cursor.rowcount>0
    except sqlite3.Error as error:
        conexion.rollback()
        print(error)
    finally:
        conexion.close()

def eliminar_todos_registros():
    conexion = conectar()
    try:
        
        cursor = conexion.cursor()
        cursor.execute("BEGIN")

        cursor.execute("DELETE FROM productos")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'productos'")

        conexion.commit()
        print("Todos los productos fueron eliminados.\n")

    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al eliminar los productos: {error}\n")

    finally:
        conexion.close()


def actualizar_registro_precio(id,nuevo_precio):
    conexion=conectar()
    try:
        
        cursor=conexion.cursor()
        cursor.execute("BEGIN")

        cursor. execute("""
            UPDATE productos
            SET precio= ?
            WHERE id = ?
        """,(nuevo_precio,id))
        conexion.commit()
    except sqlite3.Error as error:
        conexion.rollback()
        print(error)
    finally:
        conexion.close()

def actualizar_registro_nombre(id,nuevo_nombre):
    conexion=conectar()
    try:
        
        cursor=conexion.cursor()
        cursor.execute("BEGIN")
    
        cursor. execute("""
            UPDATE productos
            SET nombre= ?
            WHERE id = ?
        """,(nuevo_nombre,id))
        conexion.commit()
    except sqlite3.Error as error:
        conexion.rollback()
        print(error)
    finally:
        conexion.close()

def actualizar_registro_descripcion(id,nueva_descripcion):
    conexion=conectar()
    try:
        
        cursor=conexion.cursor()
        cursor.execute("BEGIN")
        
        cursor. execute("""
            UPDATE productos
            SET descripcion= ?
            WHERE id = ?
        """,(nueva_descripcion,id))
        conexion.commit()
    except sqlite3.Error as error:
        conexion.rollback()
        print(error)
    finally:
        conexion.close()    

def actualizar_registro_cantidad(id,nueva_cantidad):
    conexion=conectar()
    try:
        
        cursor=conexion.cursor()
        cursor.execute("BEGIN")
        
        cursor. execute("""
            UPDATE productos
            SET cantidad= ?
            WHERE id = ?
        """,(nueva_cantidad,id))
        conexion.commit()
    except sqlite3.Error as error:
        conexion.rollback()
        print(error)
    finally:
        conexion.close()

def actualizar_registro_categoria(id,nueva_categoria):

    conexion=conectar()
    try:
        
        cursor=conexion.cursor()
        cursor.execute("BEGIN")
    
        cursor. execute("""
            UPDATE productos
            SET categoria= ?
            WHERE id = ?
        """,(nueva_categoria,id))
        conexion.commit()
    except sqlite3.Error as error:
        conexion.rollback()
        print(error)
    finally:
        conexion.close()

def obtener_registros_stock(limite):
    try:
        conexion=conectar()
        cursor=conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE cantidad <= ?
            ORDER BY cantidad ASC, id ASC
            """,(limite,))
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al generar el reporte de stock: {error}")
        return []
    finally:
        conexion.close()