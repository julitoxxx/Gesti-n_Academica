# Creamos la clase alumno con sus correspondiente parametros
class Alumno:
    def __init__(self, nombre, apellido, dni, parcial1 = 0, parcial2 = 0):
        self.nombre = nombre
        self.apellido = apellido
        self.dni = dni
        self.parcial1 = parcial1
        self.parcial2 = parcial2

# definimos el metodo para calcular el resultado del alumno segun sus notas de parciales
    def calcular_resultado(self):
        suma = self.parcial1 + self.parcial2
        
# PROMOCIONA: Piso mínimo de 6 en ambos exámenes, y suma total de 13 a 20.
# Esto evita el caso de 5 y 8 (porque el 5 no cumple el mínimo de 6).
        if self.parcial1 >= 6 and self.parcial2 >= 6 and 13 <= suma <= 20:
            return "Promociona"
            
        #INTEGRADOR O FINAL: Piso mínimo de 4 en ambos exámenes.
        #Esto evita el 3+5 o el 10+2 (porque uno de los dos es menor a 4).
        elif self.parcial1 >= 4 and self.parcial2 >= 4:
            return "Integrador o Final"
            
        # RECURSA: Cualquier alumno que no cumpla las condiciones de arriba.
        # Incluye sumas menores a 8, o cualquier combinación con un aplazo (menor a 4).
        else:
            return "Recursa"

    # Convierte el objeto a diccionario para guardarlo en JSON
    def convertir_alumnos_a_json(self):
        return {
            "nombre": self.nombre,
            "apellido": self.apellido,
            "dni": self.dni,
            "parcial1": self.parcial1,
            "parcial2": self.parcial2,
            "resultado": self.calcular_resultado()
        }
        
    # Reconstruye el objeto Alumno a partir de un diccionario JSON 
    @classmethod
    def importar_alumnos_de_json(cls, datosAlumnos):
        return cls(
            nombre=datosAlumnos["nombre"],
            apellido=datosAlumnos["apellido"],
            dni=datosAlumnos["dni"],
            parcial1=datosAlumnos.get("parcial1", 0),
            parcial2=datosAlumnos.get("parcial2", 0)
        )