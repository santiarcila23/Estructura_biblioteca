from .usuario import Usuario


class Profesor(Usuario):
    def __init__(self, nombre, identificacion, email, departamento):
        super().__init__(nombre, identificacion, email)
        self.__departamento = departamento

    def get_departamento(self):
        return self.__departamento

    def set_departamento(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El departamento no puede estar vacío")
        self.__departamento = valor.strip()

    def obtener_limite_prestamos(self):
        return 5

    def calcular_dias_prestamo(self):
        return 15

    def obtener_privilegios(self):
        return "Profesor"

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'departamento': self.get_departamento()
        })
        return data

    def from_dict(self, data):
        super().from_dict(data)
        self.__departamento = data['departamento']

    def __str__(self):
        base = super().__str__()
        return f"{base} | Departamento: {self.get_departamento()}"