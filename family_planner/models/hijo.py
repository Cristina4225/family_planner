from .actividad import Actividad

class Hijo:
    def __init__(self, nombre, edad, curso):
        self.nombre = nombre
        self.edad = edad
        self.curso = curso
        self.actividades = []

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "edad": self.edad,
            "curso": self.curso,
            "actividades": [act.to_dict() for act in self.actividades]
            
        }
        
