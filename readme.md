# Sistema de gestión de inventario

Proyecto integrador desarrollado en Python como parte del curso Talento Tech.

## Descripción

Aplicación de consola para la gestión de inventario de productos. Permite administrar registros, consultar información y controlar el stock mediante una base de datos SQLite.

## Funcionalidades

- Agregar nuevos productos.
- Consultar y listar productos registrados.
- Buscar productos por nombre.
- Modificar información de productos existentes.
- Eliminar productos.
- Filtrar productos según su nivel de stock.
- Generar reportes de stock.
- Validación de datos ingresados por el usuario.

## Tecnologías y herramientas

- **Python:** lenguaje de programación.
- **SQLite:** gestión y almacenamiento de datos.
- **Colorama:** personalización de colores en la consola.
- **Rich:** presentación de información mediante tablas y otros elementos visuales.

## Estructura del proyecto

- `main.py`: punto de entrada y menú principal.
- `conexion.py`: conexión y configuración de la base de datos.
- `funciones.py`: funcionalidades e interacción con el usuario.
- `funciones_sql.py`: operaciones y consultas SQL.
- `colores.py`: constantes para la personalización de la consola.
- `inventario.db`: base de datos SQLite.

## Instalación y ejecución

1. Clonar el repositorio:

   `git clone https://github.com/gmfarinas/ProyectofinalTalentoTech.git`

2. Instalar las dependencias:

   `pip install -r requirements.txt`

3. Ejecutar el programa:

   `python main.py`

## Credenciales de prueba

- Usuario: `admin`
- Contraseña: `1234`

## Autor

Proyecto desarrollado como práctica integradora de los conocimientos adquiridos en el curso Talento Tech.