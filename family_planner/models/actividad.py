class Actividad:
    def __init__(self, nombre, dia, horario):
        self.nombre = nombre
        self.dia = dia
        self.horario = horario

    def to_dict(self):
        return {"nombre": self.nombre, "día": self.dia, "horario": self.horario}
    