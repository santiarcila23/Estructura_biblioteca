from ..models.estudiante import Estudiante
from ..models.profesor import Profesor
from ..models.investigador import Investigador
from ..models.usuario_publico import UsuarioPublico
from ..storage.json_storage import JSONStorage


class UsuarioService:
    def __init__(self, storage=None):
        self.storage = storage or JSONStorage()
        self.usuarios = self.storage.load_usuarios()

    def _save_changes(self):
        return self.storage.save_usuarios(self.usuarios)

    def get_next_id(self):
        if not self.usuarios:
            return 1
        return len(self.usuarios) + 1

    def agregar_estudiante(self, nombre, identificacion, email, carrera, semestre):
        for usuario in self.usuarios:
            if usuario.get_identificacion() == identificacion:
                print(f"❌ Ya existe un usuario con la identificación: {identificacion}")
                return False

        nuevo_estudiante = Estudiante(nombre, identificacion, email, carrera, semestre)
        self.usuarios.append(nuevo_estudiante)

        if self._save_changes():
            print(f"✅ Estudiante '{nombre}' agregado con ID: {identificacion}")
            return identificacion
        else:
            self.usuarios.remove(nuevo_estudiante)
            print("❌ Error al guardar el estudiante")
            return False

    def agregar_profesor(self, nombre, identificacion, email, departamento):
        for usuario in self.usuarios:
            if usuario.get_identificacion() == identificacion:
                print(f"❌ Ya existe un usuario con la identificación: {identificacion}")
                return False

        nuevo_profesor = Profesor(nombre, identificacion, email, departamento)
        self.usuarios.append(nuevo_profesor)

        if self._save_changes():
            print(f"✅ Profesor '{nombre}' agregado con ID: {identificacion}")
            return identificacion
        else:
            self.usuarios.remove(nuevo_profesor)
            print("❌ Error al guardar el profesor")
            return False

    def agregar_investigador(self, nombre, identificacion, email, area_investigacion):
        for usuario in self.usuarios:
            if usuario.get_identificacion() == identificacion:
                print(f"❌ Ya existe un usuario con la identificación: {identificacion}")
                return False

        nuevo_investigador = Investigador(nombre, identificacion, email, area_investigacion)
        self.usuarios.append(nuevo_investigador)

        if self._save_changes():
            print(f"✅ Investigador '{nombre}' agregado con ID: {identificacion}")
            return identificacion
        else:
            self.usuarios.remove(nuevo_investigador)
            print("❌ Error al guardar el investigador")
            return False

    def agregar_usuario_publico(self, nombre, identificacion, email):
        for usuario in self.usuarios:
            if usuario.get_identificacion() == identificacion:
                print(f"❌ Ya existe un usuario con la identificación: {identificacion}")
                return False

        nuevo_publico = UsuarioPublico(nombre, identificacion, email)
        self.usuarios.append(nuevo_publico)

        if self._save_changes():
            print(f"✅ Usuario público '{nombre}' agregado con ID: {identificacion}")
            return identificacion
        else:
            self.usuarios.remove(nuevo_publico)
            print("❌ Error al guardar el usuario público")
            return False

    def obtener_todos_usuarios(self):
        return self.usuarios.copy()

    def buscar_por_identificacion(self, identificacion):
        for usuario in self.usuarios:
            if usuario.get_identificacion() == identificacion:
                return usuario
        return None

    def buscar_por_nombre(self, nombre):
        resultados = []
        for usuario in self.usuarios:
            if nombre.lower() in usuario.get_nombre().lower():
                resultados.append(usuario)
        return resultados

    def filtrar_por_tipo(self, tipo):
        resultados = []
        for usuario in self.usuarios:
            if usuario.obtener_privilegios() == tipo:
                resultados.append(usuario)
        return resultados

    def agregar_prestamo_usuario(self, identificacion, material):
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            return False, "Usuario no encontrado"

        return usuario.agregar_prestamo(material), "Préstamo agregado"

    def devolver_prestamo_usuario(self, identificacion, material_id):
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            return False

        return usuario.devolver_prestamo(material_id)

    def obtener_estadisticas(self):
        if not self.usuarios:
            return {"total": 0}

        tipos = {}
        for usuario in self.usuarios:
            tipo = usuario.obtener_privilegios()
            tipos[tipo] = tipos.get(tipo, 0) + 1

        return {
            "total": len(self.usuarios),
            "tipos": tipos
        }

    def eliminar_usuario(self, identificacion):
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            print(f"❌ No se encontró usuario con ID: {identificacion}")
            return False

        print(f"📋 Usuario a eliminar: {usuario}")

        self.usuarios.remove(usuario)

        if self._save_changes():
            print(f"✅ Usuario {identificacion} eliminado correctamente")
            return True
        else:
            self.usuarios.append(usuario)
            print("❌ Error al guardar cambios. Usuario restaurado.")
            return False

    def generar_reporte_usuario(self, identificacion):
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            return None

        return usuario.generar_reporte()

    def puede_solicitar_prestamo(self, identificacion):
        """Verifica si el usuario puede solicitar más préstamos"""
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            return False, "Usuario no encontrado"

        historial = usuario.get_historial_prestamos()
        prestamos_activos = [p for p in historial if p.get('estado') == 'activo']

        limite = usuario.obtener_limite_prestamos()
        if len(prestamos_activos) >= limite:
            return False, f"Límite alcanzado. Máximo {limite} préstamos activos"

        disponibles = limite - len(prestamos_activos)
        return True, f"Puede solicitar préstamo. Disponibles: {disponibles}/{limite}"

    def obtener_prestamos_activos(self, identificacion):
        """Obtiene los préstamos activos de un usuario"""
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            return []

        historial = usuario.get_historial_prestamos()
        return [p for p in historial if p.get('estado') == 'activo']

    def prestar_material(self, identificacion, material):
        """Realiza un préstamo de material a un usuario"""
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            return False, "Usuario no encontrado"

        puede, mensaje = self.puede_solicitar_prestamo(identificacion)
        if not puede:
            return False, mensaje

        resultado, _ = self.agregar_prestamo_usuario(identificacion, material)
        if resultado:
            if self._save_changes():
                dias = usuario.calcular_dias_prestamo()
                return True, f"Préstamo exitoso. Devolver en {dias} días"
            else:
                usuario.devolver_prestamo(material.get_codigo_unico())
                return False, "Error al guardar cambios"

        return False, "Error al agregar préstamo"

    def obtener_privilegios_usuario(self, identificacion):
        """Obtiene los privilegios completos de un usuario"""
        usuario = self.buscar_por_identificacion(identificacion)
        if not usuario:
            return None

        prestamos_activos = self.obtener_prestamos_activos(identificacion)

        return {
            'usuario': str(usuario),
            'nombre': usuario.get_nombre(),
            'tipo': usuario.obtener_privilegios(),
            'limite_prestamos': usuario.obtener_limite_prestamos(),
            'dias_prestamo': usuario.calcular_dias_prestamo(),
            'prestamos_activos': len(prestamos_activos),
            'puede_solicitar_mas': len(prestamos_activos) < usuario.obtener_limite_prestamos(),
            'prestamos_activos_lista': prestamos_activos,
            'disponibles': usuario.obtener_limite_prestamos() - len(prestamos_activos)
        }

    def reload_usuarios(self):
        self.usuarios = self.storage.load_usuarios()
        print(f"🔄 Usuarios recargados. Total: {len(self.usuarios)}")

    def get_storage_info(self):
        return self.storage.get_file_info()