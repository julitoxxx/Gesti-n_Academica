#importamos las bibliotecas necesarias 
import json
import os
from moldes.materia import Materia

class Manejador_base_datos:
    def __init__(self):
#Obtenemos la ruta exacta donde está este archivo (manejador_BaseDatos.py) y nos quedamos solo con la carpeta donde está ubicado, para luego crear la ruta del archivo JSON donde se guardarán los datos de las materias y alumnos.
        archivo_actual = os.path.dirname(os.path.abspath(__file__))

#Creamos la ruta completa del archivo JSON donde se guardarán los datos de las materias y alumnos
        self.rutaDelArchivo_actual = os.path.join(archivo_actual, "datos.json")
        
#Si el archivo JSON no existe, lo inicializa con una lista vacía
        if not os.path.exists(self.rutaDelArchivo_actual):
            self.guardar_datos([])

#Abre el JSON, lo lee y devuelve una lista de objetos Materia.
    def leer_datos(self):  
        try:
            with open(self.rutaDelArchivo_actual, 'r', encoding='utf-8') as json_file:
                datos_json = json.load(json_file)
                return [Materia.importar_materia_de_json(m) for m in datos_json]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

#Toma la lista de objetos Materia, las modifica/agrega y las guarda de nuevo en el JSON.
    def guardar_datos(self, lista_materias):
        datos_json = [materia.convertir_materia_a_json() for materia in lista_materias]
        with open(self.rutaDelArchivo_actual, 'w', encoding='utf-8') as json_file:
            json.dump(datos_json, json_file, indent=4, ensure_ascii=False)