class Usuario:
    def __init__(self, nombre, identificacion, email):
        self.__nombre = nombre
        self.__identificacion = identificacion
        self.__email = email
        from datetime import datetime
        self.__fecha_registro = datetime.now().isoformat()
        self._historial_prestamos = []

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.__nombre = valor.strip()

    def get_identificacion(self):
        return self.__identificacion

    def set_identificacion(self, valor):
        if not valor or not valor.strip():
            raise ValueError("La identificación no puede estar vacía")
        self.__identificacion = valor.strip()

    def get_email(self):
        return self.__email

    def set_email(self, valor):
        if not valor or '@' not in valor:
            raise ValueError("Email inválido")
        self.__email = valor.strip()

    def get_fecha_registro(self):
        return self.__fecha_registro

    def obtener_limite_prestamos(self):
        raise NotImplementedError("Este método debe ser implementado en las clases hijas")

    def calcular_dias_prestamo(self):
        raise NotImplementedError("Este método debe ser implementado en las clases hijas")

    def obtener_privilegios(self):
        raise NotImplementedError("Este método debe ser implementado en las clases hijas")

    def agregar_prestamo(self, material):
        if not material:
            raise ValueError("Material no puede estar vacío")

        if self.__validar_limite_prestamos():
            self._historial_prestamos.append({
                'material': material,
                'fecha_prestamo': self.get_fecha_registro(),
                'estado': 'activo'
            })
            return True
        return False

    def __validar_limite_prestamos(self):
        prestamos_activos = [p for p in self._historial_prestamos if p['estado'] == 'activo']
        return len(prestamos_activos) < self.obtener_limite_prestamos()

    def get_historial_prestamos(self):
        return self._historial_prestamos.copy()

    def devolver_prestamo(self, material_id):
        for prestamo in self._historial_prestamos:
            if prestamo['material'].get_codigo_unico() == material_id and prestamo['estado'] == 'activo':
                prestamo['estado'] = 'devuelto'
                prestamo['fecha_devolucion'] = self.get_fecha_registro()
                return True
        return False

    def generar_reporte(self):
        prestamos_activos = [p for p in self._historial_prestamos if p['estado'] == 'activo']
        prestamos_devueltos = [p for p in self._historial_prestamos if p['estado'] == 'devuelto']

        return {
            'nombre': self.get_nombre(),
            'tipo': self.obtener_privilegios(),
            'total_prestamos': len(self._historial_prestamos),
            'activos': len(prestamos_activos),
            'devueltos': len(prestamos_devueltos),
            'limite': self.obtener_limite_prestamos(),
            'dias_prestamo': self.calcular_dias_prestamo()
        }

    def to_dict(self):
        return {
            'nombre': self.get_nombre(),
            'identificacion': self.get_identificacion(),
            'email': self.get_email(),
            'fecha_registro': self.get_fecha_registro(),
            'tipo': self.obtener_privilegios(),
            'historial_prestamos': self._historial_prestamos
        }

    def from_dict(self, data):
        self.__nombre = data['nombre']
        self.__identificacion = data['identificacion']
        self.__email = data['email']
        self.__fecha_registro = data['fecha_registro']
        self._historial_prestamos = data['historial_prestamos']

    def __str__(self):
        return f"{self.get_identificacion()} - {self.get_nombre()} ({self.obtener_privilegios()})"