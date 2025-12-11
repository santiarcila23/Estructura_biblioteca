from .usuario import Usuario


class UsuarioPublico(Usuario):
    def __init__(self, nombre, identificacion, email):
        super().__init__(nombre, identificacion, email)

    def obtener_limite_prestamos(self):
        return 2

    def calcular_dias_prestamo(self):
        return 5

    def obtener_privilegios(self):
        return "Usuario Público"

    def to_dict(self):
        return super().to_dict()

    def from_dict(self, data):
        super().from_dict(data)

    def __str__(self):
        return super().__str__()