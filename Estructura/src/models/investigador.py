from .usuario import Usuario


class Investigador(Usuario):
    def __init__(self, nombre, identificacion, email, area_investigacion):
        super().__init__(nombre, identificacion, email)
        self.__area_investigacion = area_investigacion

    def get_area_investigacion(self):
        return self.__area_investigacion

    def set_area_investigacion(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El área de investigación no puede estar vacía")
        self.__area_investigacion = valor.strip()

    def obtener_limite_prestamos(self):
        return 10

    def calcular_dias_prestamo(self):
        return 30

    def obtener_privilegios(self):
        return "Investigador"

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'area_investigacion': self.get_area_investigacion()
        })
        return data

    def from_dict(self, data):
        super().from_dict(data)
        self.__area_investigacion = data['area_investigacion']

    def __str__(self):
        base = super().__str__()
        return f"{base} | Área: {self.get_area_investigacion()}"