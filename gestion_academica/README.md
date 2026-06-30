# Gestión Académica Simplificada

**Gestión Académica Simplificada** es una aplicación de escritorio desarrollada en Python utilizando la biblioteca gráfica `wxPython`. Está diseñada para facilitar la administración de materias, alumnos y calificaciones en instituciones educativas, permitiendo un manejo rápido, local y sin necesidad de conexión a internet.


# Características Principales

* **Gestión de Aulas (Materias):** Creación, visualización y eliminación de materias con sus respectivos datos institucionales (Sede, Comisión, Año, Turno).
* **ABM de Alumnos:** Agregar nuevos alumnos, editar sus datos personales y registrar sus calificaciones.
* **Validación de Datos Inteligente:** Control automático para que los nombres tengan mayúsculas iniciales, los DNI solo contengan hasta 8 números, y las notas acepten decimales con redondeo automático.
* **Cálculo Automático de Estado:** El sistema evalúa automáticamente las notas de los parciales para determinar si el alumno **Promociona** (>=7), va a **Integrador o Final** (>=4) o **Recursa** (<4).
* **Buscador en Tiempo Real:** Filtro rápido de alumnos mediante su DNI.
* **Almacenamiento Local:** Los datos persisten de manera segura y ligera en un archivo ".json".
* **Exportación a PDF:** Generación e impresión de un listado de alumnos con formato de tabla y encabezados formales listos para guardar en PDF.

# Requisitos Previos

Para ejecutar este programa en tu computadora, vas a necesitar tener instalado:

 #La biblioteca **wxPython** (versión 4.2.1 o superior).


# Instalación y Ejecución

1. Cloná o descargá este repositorio en tu computadora.
2. Abrí una terminal o consola de comandos dentro de la carpeta raíz del proyecto ("gestion_academica").
3. Instalá las dependencias necesarias ejecutando el siguiente comando:
   ```bash
   pip install -r requirements.txt
   
3. ejecuta el programa desde la terminal de tu programa de preferencia (ej:vscode) con el siguiente comando:
   python3 main.py

# Estructura del proyecto

gestion_academica/
│
├── assets/
│   └── logo.png             # Logo utilizado en la interfaz y pantalla de carga.
│
├── database/
│   ├── __init__.py          # Indica que este directorio es un módulo de Python.
│   ├── datos.json           # Base de datos local (se autogenera si no existe).
│   └── db_manager.py        # Gestor de lectura, escritura y serialización del JSON.
│
├── models/
│   ├── __init__.py          # Indica que este directorio es un módulo de Python.
│   ├── alumno.py            # Clase Alumno con la lógica de notas y estados académicos.
│   └── materia.py           # Clase Materia que agrupa la información y la lista de alumnos.
│
├── UI/
│   ├── __init__.py          # Indica que este directorio es un módulo de Python.
│   ├── about_dialog.py      # Ventana de créditos del software.
│   ├── aulas_panel.py       # Interfaz de lista de materias creadas y "Modo Borrar".
│   ├── dialogs.py           # Formulario de creación de una nueva materia.
│   ├── help_dialog.py       # Ventana de ayuda con el manual de usuario.
│   ├── main_frame.py        # Contenedor principal de la aplicación y Menú de inicio.
│   ├── materia_frame.py     # Gestor del aula (Tabla de alumnos, búsqueda, edición e impresión).
│   └── splash_screen.py     # Pantalla de carga animada inicial.
│
├── main.py                  # Punto de entrada para ejecutar la aplicación.
├── requirements.txt         # Listado de librerías requeridas por pip.
└── README.md                # Documentación del proyecto.
