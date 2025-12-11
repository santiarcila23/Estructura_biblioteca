from .usuario import Usuario


class Estudiante(Usuario):
    def __init__(self, nombre, identificacion, email, carrera, semestre):
        super().__init__(nombre, identificacion, email)
        self.__carrera = carrera
        self.__semestre = semestre

    def get_carrera(self):
        return self.__carrera

    def set_carrera(self, valor):
        if not valor or not valor.strip():
            raise ValueError("La carrera no puede estar vacía")
        self.__carrera = valor.strip()

    def get_semestre(self):
        return self.__semestre

    def set_semestre(self, valor):
        if not isinstance(valor, int) or valor < 1 or valor > 12:
            raise ValueError("El semestre debe ser entre 1 y 12")
        self.__semestre = valor

    def obtener_limite_prestamos(self):
        return 3

    def calcular_dias_prestamo(self):
        return 7

    def obtener_privilegios(self):
        return "Estudiante"

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'carrera': self.get_carrera(),
            'semestre': self.get_semestre()
        })
        return data

    def from_dict(self, data):
        super().from_dict(data)
        self.__carrera = data['carrera']
        self.__semestre = data['semestre']

    def __str__(self):
        base = super().__str__()
        return f"{base} | Carrera: {self.get_carrera()} | Semestre: {self.get_semestre()}"