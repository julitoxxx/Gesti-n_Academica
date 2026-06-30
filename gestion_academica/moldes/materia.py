#Importamos del archivo alumno la clase alumno
from .alumno import Alumno

#Creamos la clase Materia con sus correspondientes parametros
class Materia:
    def __init__(self, nombre, comision, anio, turno, institucion, sede, localidad):
        self.nombre = nombre
        self.comision = comision
        self.anio = anio 
        self.turno = turno
        self.institucion = institucion
        self.sede = sede
        self.localidad = localidad
        self.alumnos = [] # Aquí se guardarán los objetos Alumno

# Agrega un alumno a la lista de alumnos de la materia
    def agregar_alumno(self, alumno):
        self.alumnos.append(alumno)

 #Convierte la materia y su lista de alumnos a diccionario
    def convertir_materia_a_json(self):
        return {
            "nombre": self.nombre,
            "comision": self.comision,
            "anio": self.anio,
            "turno": self.turno,
            "institucion": self.institucion,
            "sede": self.sede,
            "localidad": self.localidad,
# Llama al convertir_alumnos_a_json() de cada alumno en la lista
            "alumnos": [alumno.convertir_alumnos_a_json() for alumno in self.alumnos]
        }

#Reconstruye la Materia y sus alumnos desde el JSON
    @classmethod
    def importar_materia_de_json(cls, datosMateria):
        materia = cls(
            nombre=datosMateria["nombre"],
            comision=datosMateria["comision"],
            anio=datosMateria["anio"],
            turno=datosMateria["turno"],
            institucion=datosMateria["institucion"],
            sede=datosMateria["sede"],
            localidad=datosMateria["localidad"]
        )
# Si la materia ya tenía alumnos guardados, los reconstruye
        if "alumnos" in datosMateria:
            materia.alumnos = [Alumno.importar_alumnos_de_json(a) for a in datosMateria["alumnos"]]
        return materia