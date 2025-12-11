from ..services.usuario_service import UsuarioService


class UsuarioMenu:
    def __init__(self, usuario_service=None):
        self.service = usuario_service or UsuarioService()
        self.materiales_ejemplo = self._crear_materiales_ejemplo()

    def _crear_materiales_ejemplo(self):
        """Crea materiales de ejemplo para préstamos"""
        materiales = []

        class MaterialEjemplo:
            def __init__(self, codigo, titulo, tipo):
                self.__codigo = codigo
                self.__titulo = titulo
                self.__tipo = tipo

            def get_codigo_unico(self):
                return self.__codigo

            def get_titulo(self):
                return self.__titulo

            def get_tipo(self):
                return self.__tipo

            def __str__(self):
                return f"{self.__codigo} - {self.__titulo} ({self.__tipo})"

        materiales.append(MaterialEjemplo("LF001", "Cien Años de Soledad", "Libro Físico"))
        materiales.append(MaterialEjemplo("LE001", "Python Crash Course", "Libro Electrónico"))
        materiales.append(MaterialEjemplo("RV001", "National Geographic", "Revista"))
        materiales.append(MaterialEjemplo("AL001", "1984 Audiolibro", "Audiolibro"))
        materiales.append(MaterialEjemplo("LF002", "Física Universitaria", "Libro Físico"))
        materiales.append(MaterialEjemplo("LE002", "Clean Code", "Libro Electrónico"))
        materiales.append(MaterialEjemplo("LF003", "El Quijote", "Libro Físico"))
        materiales.append(MaterialEjemplo("LE003", "Deep Learning", "Libro Electrónico"))

        return materiales

    def show_menu(self):
        print("\n" + "=" * 60)
        print("👥 SISTEMA DE USUARIOS Y MEMBRESÍAS")
        print("=" * 60)
        print("1️⃣  Ver todos los usuarios")
        print("2️⃣  Agregar nuevo usuario")
        print("3️⃣  Buscar usuario por identificación")
        print("4️⃣  Buscar usuario por nombre")
        print("5️⃣  Filtrar por tipo de usuario")
        print("6️⃣  Realizar préstamo")
        print("7️⃣  Ver préstamos activos")
        print("8️⃣  Ver privilegios de usuario")
        print("9️⃣  Generar reporte de usuario")
        print("🔟  Estadísticas del sistema")
        print("1️⃣1️⃣ Eliminar usuario")
        print("1️⃣2️⃣ Demostrar validación de préstamos")
        print("0️⃣  Salir")
        print("-" * 60)

    def get_input(self, prompt, input_type=str):
        while True:
            try:
                value = input(prompt).strip()
                if input_type == int:
                    return int(value)
                elif input_type == str:
                    return value
            except ValueError:
                print("❌ Por favor ingresa un valor válido")
            except KeyboardInterrupt:
                print("\n👋 ¡Hasta luego!")
                exit()

    def display_usuarios(self, usuarios, title="Usuarios"):
        if not usuarios:
            print(f"❌ No hay {title.lower()} para mostrar")
            return

        print(f"\n📋 {title.upper()}")
        print("📊 Total:", len(usuarios))
        print("-" * 80)
        for usuario in usuarios:
            print(usuario)

    def handle_ver_todos(self):
        usuarios = self.service.obtener_todos_usuarios()
        self.display_usuarios(usuarios, "Todos los usuarios")

    def handle_agregar_usuario(self):
        print("\n📝 AGREGAR NUEVO USUARIO")
        print("1. Estudiante")
        print("2. Profesor")
        print("3. Investigador")
        print("4. Usuario Público")
        print("0. Cancelar")

        opcion = self.get_input("🔍 Selecciona el tipo de usuario: ", str)

        if opcion == "0":
            return

        nombre = self.get_input("Nombre completo: ")
        identificacion = self.get_input("Identificación: ")
        email = self.get_input("Email: ")

        if opcion == "1":
            carrera = self.get_input("Carrera: ")
            semestre = self.get_input("Semestre: ")
            self.service.agregar_estudiante(nombre, identificacion, email, carrera, semestre)

        elif opcion == "2":
            departamento = self.get_input("Departamento: ")
            self.service.agregar_profesor(nombre, identificacion, email, departamento)

        elif opcion == "3":
            area = self.get_input("Área de investigación: ")
            self.service.agregar_investigador(nombre, identificacion, email, area)

        elif opcion == "4":
            self.service.agregar_usuario_publico(nombre, identificacion, email)

        else:
            print("❌ Opción inválida")

    def handle_buscar_por_identificacion(self):
        identificacion = self.get_input("📝 Ingresa la identificación del usuario: ")
        usuario = self.service.buscar_por_identificacion(identificacion)
        if usuario:
            print(f"\n✅ Usuario encontrado:")
            print(usuario)
            print(f"📊 Información:")
            print(f"  Límite de préstamos: {usuario.obtener_limite_prestamos()}")
            print(f"  Días de préstamo: {usuario.calcular_dias_prestamo()}")
            print(f"  Préstamos activos: {len(self.service.obtener_prestamos_activos(identificacion))}")
        else:
            print(f"❌ No se encontró usuario con identificación: {identificacion}")

    def handle_buscar_por_nombre(self):
        nombre = self.get_input("📝 Ingresa el nombre a buscar: ")
        resultados = self.service.buscar_por_nombre(nombre)
        self.display_usuarios(resultados, f"Resultados para: '{nombre}'")

    def handle_filtrar_por_tipo(self):
        print("\n📋 TIPOS DE USUARIO")
        print("1. Estudiante")
        print("2. Profesor")
        print("3. Investigador")
        print("4. Usuario Público")

        opcion = self.get_input("🔍 Selecciona el tipo: ", str)

        tipo_map = {
            "1": "Estudiante",
            "2": "Profesor",
            "3": "Investigador",
            "4": "Usuario Público"
        }

        if opcion in tipo_map:
            resultados = self.service.filtrar_por_tipo(tipo_map[opcion])
            self.display_usuarios(resultados, f"Usuarios tipo: {tipo_map[opcion]}")
        else:
            print("❌ Opción inválida")

    def handle_realizar_prestamo(self):
        print("\n📚 REALIZAR PRÉSTAMO")
        print("-" * 40)

        identificacion = self.get_input("Identificación del usuario: ")
        usuario = self.service.buscar_por_identificacion(identificacion)

        if not usuario:
            print(f"❌ No se encontró usuario con ID: {identificacion}")
            return

        puede, mensaje = self.service.puede_solicitar_prestamo(identificacion)

        print(f"\n👤 Usuario: {usuario}")
        print(f"📊 Estado: {mensaje}")

        if not puede:
            print("❌ No se puede realizar el préstamo")
            activos = self.service.obtener_prestamos_activos(identificacion)
            if activos:
                print("\n📋 PRÉSTAMOS ACTIVOS:")
                for i, prestamo in enumerate(activos, 1):
                    material = prestamo.get('material', 'Material no disponible')
                    print(f"  {i}. {material}")
            return

        print("\n📚 MATERIALES DISPONIBLES:")
        for i, material in enumerate(self.materiales_ejemplo, 1):
            print(f"  {i}. {material}")

        try:
            opcion = int(self.get_input("\nSelecciona el material (número): "))
            if opcion < 1 or opcion > len(self.materiales_ejemplo):
                print("❌ Opción inválida")
                return

            material_seleccionado = self.materiales_ejemplo[opcion - 1]

            print(f"\n📋 CONFIRMAR PRÉSTAMO")
            print(f"Usuario: {usuario}")
            print(f"Material: {material_seleccionado}")
            print(f"Días de préstamo: {usuario.calcular_dias_prestamo()}")

            confirmar = self.get_input("\n¿Confirmar préstamo? (s/N): ").lower()
            if confirmar in ['s', 'si', 'sí', 'yes', 'y']:
                exito, mensaje = self.service.prestar_material(identificacion, material_seleccionado)
                if exito:
                    print(f"✅ {mensaje}")
                else:
                    print(f"❌ {mensaje}")
            else:
                print("❌ Préstamo cancelado")

        except ValueError:
            print("❌ Por favor ingresa un número válido")

    def handle_ver_prestamos_activos(self):
        identificacion = self.get_input("Identificación del usuario: ")

        prestamos = self.service.obtener_prestamos_activos(identificacion)

        if not prestamos:
            print(f"❌ No hay préstamos activos para el usuario {identificacion}")
            return

        usuario = self.service.buscar_por_identificacion(identificacion)
        print(f"\n📋 PRÉSTAMOS ACTIVOS DE: {usuario}")
        print(f"📊 Total activos: {len(prestamos)} / {usuario.obtener_limite_prestamos()}")
        print("-" * 60)

        for i, prestamo in enumerate(prestamos, 1):
            material = prestamo.get('material', 'Material no disponible')
            fecha = prestamo.get('fecha_prestamo', 'Fecha no disponible')
            print(f"{i}. {material}")
            print(f"   Fecha préstamo: {fecha}")
            print(f"   Estado: {prestamo.get('estado', 'desconocido')}")
            print()

    def handle_ver_privilegios(self):
        identificacion = self.get_input("Identificación del usuario: ")

        privilegios = self.service.obtener_privilegios_usuario(identificacion)

        if not privilegios:
            print(f"❌ No se encontró usuario con ID: {identificacion}")
            return

        print(f"\n👑 PRIVILEGIOS Y LÍMITES")
        print("=" * 50)
        print(f"👤 Usuario: {privilegios['nombre']}")
        print(f"🎯 Tipo: {privilegios['tipo']}")
        print(f"📊 Límite de préstamos: {privilegios['limite_prestamos']} materiales")
        print(f"📅 Días de préstamo: {privilegios['dias_prestamo']} días")
        print(f"📚 Préstamos activos: {privilegios['prestamos_activos']}")

        if privilegios['puede_solicitar_mas']:
            print(f"✅ Puede solicitar {privilegios['disponibles']} préstamos más")
        else:
            print("❌ Límite de préstamos alcanzado")
            print(f"   Debe devolver materiales para solicitar más")

        if privilegios['prestamos_activos_lista']:
            print("\n📋 PRÉSTAMOS ACTIVOS:")
            for i, prestamo in enumerate(privilegios['prestamos_activos_lista'], 1):
                material = prestamo.get('material', 'Material')
                print(f"  {i}. {material}")

    def handle_generar_reporte(self):
        identificacion = self.get_input("📝 Identificación del usuario: ")
        reporte = self.service.generar_reporte_usuario(identificacion)

        if reporte:
            print(f"\n📊 REPORTE DE USUARIO")
            print("=" * 40)
            print(f"Nombre: {reporte['nombre']}")
            print(f"Tipo: {reporte['tipo']}")
            print(f"Total préstamos: {reporte['total_prestamos']}")
            print(f"Préstamos activos: {reporte['activos']}")
            print(f"Préstamos devueltos: {reporte['devueltos']}")
            print(f"Límite de préstamos: {reporte['limite']}")
            print(f"Días de préstamo: {reporte['dias_prestamo']}")
        else:
            print(f"❌ No se encontró usuario con identificación: {identificacion}")

    def handle_estadisticas(self):
        stats = self.service.obtener_estadisticas()

        print(f"\n📊 ESTADÍSTICAS DEL SISTEMA")
        print("=" * 30)
        print(f"Total de usuarios: {stats['total']}")

        if stats['total'] > 0:
            print("\n👥 Distribución por tipo:")
            for tipo, cantidad in stats['tipos'].items():
                print(f"  {tipo}: {cantidad} usuarios")

    def handle_eliminar_usuario(self):
        identificacion = self.get_input("📝 Identificación del usuario a eliminar: ")

        usuario = self.service.buscar_por_identificacion(identificacion)
        if not usuario:
            print(f"❌ No se encontró usuario con identificación: {identificacion}")
            return

        print(f"\n⚠️  USUARIO A ELIMINAR")
        print(usuario)

        confirm = self.get_input("\n¿Estás seguro de eliminar este usuario? (s/N): ").lower()
        if confirm in ['s', 'si', 'sí', 'yes', 'y']:
            self.service.eliminar_usuario(identificacion)
        else:
            print("❌ Eliminación cancelada")

    def handle_demo_validacion(self):
        """Demostración de validación de préstamos"""
        print("\n" + "=" * 70)
        print("DEMOSTRACIÓN: VALIDACIÓN DE LÍMITES DE PRÉSTAMOS")
        print("=" * 70)

        print("\n📚 CREANDO USUARIOS DE DEMOSTRACIÓN...")

        # Crear usuarios de demostración
        print("\n👤 Creando estudiante de demostración...")
        estudiante_id = self.service.agregar_estudiante(
            "Ana López DEMO", "DEMO1001", "demo_est@edu.com", "Ingeniería", 5
        )

        print("👤 Creando profesor de demostración...")
        profesor_id = self.service.agregar_profesor(
            "Dr. Martínez DEMO", "DEMO2001", "demo_prof@edu.com", "Matemáticas"
        )

        # Verificar que se crearon
        estudiante = self.service.buscar_por_identificacion("DEMO1001")
        profesor = self.service.buscar_por_identificacion("DEMO2001")

        if not estudiante or not profesor:
            print("❌ Error creando usuarios de demostración")
            return

        print("\n✅ Usuarios creados exitosamente")

        print("\n📊 COMPARACIÓN DE PRIVILEGIOS:")
        print("-" * 60)

        usuarios_demo = [estudiante, profesor]

        for usuario in usuarios_demo:
            print(f"\n👤 {usuario.get_nombre()} ({usuario.obtener_privilegios()}):")
            print(f"   • Límite de préstamos: {usuario.obtener_limite_prestamos()}")
            print(f"   • Días por préstamo: {usuario.calcular_dias_prestamo()}")

        print("\n" + "=" * 70)
        print("SIMULACIÓN: ESTUDIANTE INTENTANDO 4 PRÉSTAMOS (LÍMITE: 3)")
        print("=" * 70)

        print(f"\n🎯 Estudiante: {estudiante.get_nombre()}")
        print(f"📊 Límite máximo: {estudiante.obtener_limite_prestamos()} préstamos")

        # Realizar préstamos de demostración
        materiales_demo = self.materiales_ejemplo[:4]  # Tomar 4 materiales

        for i, material in enumerate(materiales_demo, 1):
            print(f"\n📖 Intentando préstamo {i}: {material}")

            puede, mensaje = self.service.puede_solicitar_prestamo("DEMO1001")
            print(f"   Verificación: {mensaje}")

            if puede:
                exito, resultado = self.service.prestar_material("DEMO1001", material)
                if exito:
                    print(f"   ✅ PRÉSTamo ACEPTADO: {resultado}")
                else:
                    print(f"   ❌ ERROR: {resultado}")
            else:
                print(f"   ❌ PRÉSTAMO RECHAZADO: Límite alcanzado")
                print(f"   ⚠️  El estudiante NO puede tener el {i}º préstamo")
                if i == 4:
                    print(f"   📌 DEMOSTRACIÓN EXITOSA: Se validó que un estudiante")
                    print(f"      NO puede solicitar el 4º libro si ya tiene 3")
                break

        print("\n" + "=" * 70)
        print("SIMULACIÓN: PROFESOR CON MÁS PRIVILEGIOS")
        print("=" * 70)

        print(f"\n🎯 Profesor: {profesor.get_nombre()}")
        print(f"📊 Límite máximo: {profesor.obtener_limite_prestamos()} préstamos")

        # Limpiar cualquier préstamo previo del profesor
        for i in range(5):
            puede, _ = self.service.puede_solicitar_prestamo("DEMO2001")
            if puede:
                material = self.materiales_ejemplo[i % len(self.materiales_ejemplo)]
                self.service.prestar_material("DEMO2001", material)

        # Intentar uno más (el 6º)
        print(f"\n📖 Intentando préstamo 6...")
        puede, mensaje = self.service.puede_solicitar_prestamo("DEMO2001")
        print(f"   Verificación: {mensaje}")

        if not puede:
            print(f"   ❌ PRÉSTAMO RECHAZADO: Límite de profesor alcanzado")
            print(f"   ⚠️  El profesor NO puede tener más de {profesor.obtener_limite_prestamos()} préstamos")

        print("\n" + "=" * 70)
        print("VERIFICACIÓN DE ENCAPSULAMIENTO")
        print("=" * 70)

        print("\n🔒 Intentando acceder a atributos privados del estudiante...")
        try:
            # Esto debería fallar
            print(f"❌ Acceso directo: estudiante.__nombre")
            print(estudiante.__nombre)
        except AttributeError as e:
            print(f"✅ Correcto: No se puede acceder directamente")
            print(f"   Error: {str(e)[:50]}...")

        print("\n✅ Acceso correcto mediante getters:")
        print(f"   estudiante.get_nombre() = {estudiante.get_nombre()}")
        print(f"   estudiante.get_identificacion() = {estudiante.get_identificacion()}")

        print("\n" + "=" * 70)
        print("RESUMEN DE LOS 4 PILARES DE POO DEMOSTRADOS")
        print("=" * 70)

        print("\n1. ✅ ENCAPSULAMIENTO:")
        print("   • Atributos privados (__nombre, __identificacion)")
        print("   • Solo accesibles mediante getters/setters")

        print("\n2. ✅ HERENCIA:")
        print("   • Usuario (clase base)")
        print("   • Estudiante, Profesor, Investigador, UsuarioPúblico (clases hijas)")

        print("\n3. ✅ POLIMORFISMO:")
        print("   • obtener_limite_prestamos() diferente en cada clase")
        print("   • calcular_dias_prestamo() diferente en cada clase")
        print("   • obtener_privilegios() diferente en cada clase")

        print("\n4. ✅ ABSTRACCIÓN:")
        print("   • Clase Usuario define interfaz común")
        print("   • Métodos abstractos que deben implementarse")

        print("\n5. ✅ VALIDACIÓN DE LÍMITES:")
        print("   • Estudiante: Máximo 3 préstamos ✓")
        print("   • Profesor: Máximo 5 préstamos ✓")
        print("   • Investigador: Máximo 10 préstamos")
        print("   • Usuario Público: Máximo 2 préstamos")

        print("\n🎯 DEMOSTRACIÓN COMPLETADA EXITOSAMENTE")

        # Limpiar usuarios de demostración
        print("\n🧹 Limpiando usuarios de demostración...")
        self.service.eliminar_usuario("DEMO1001")
        self.service.eliminar_usuario("DEMO2001")
        print("✅ Usuarios de demostración eliminados")

    def pause(self):
        input("\n⏸️ Presiona Enter para continuar...")

    def run(self):
        print("🚀 Iniciando Sistema de Usuarios y Membresías...")

        try:
            while True:
                self.show_menu()
                option = self.get_input("🔍 Selecciona una opción: ", str)

                if option == "0":
                    print("\n👋 ¡Hasta luego!")
                    break

                elif option == "1":
                    self.handle_ver_todos()
                elif option == "2":
                    self.handle_agregar_usuario()
                elif option == "3":
                    self.handle_buscar_por_identificacion()
                elif option == "4":
                    self.handle_buscar_por_nombre()
                elif option == "5":
                    self.handle_filtrar_por_tipo()
                elif option == "6":
                    self.handle_realizar_prestamo()
                elif option == "7":
                    self.handle_ver_prestamos_activos()
                elif option == "8":
                    self.handle_ver_privilegios()
                elif option == "9":
                    self.handle_generar_reporte()
                elif option == "10":
                    self.handle_estadisticas()
                elif option == "11":
                    self.handle_eliminar_usuario()
                elif option == "12":
                    self.handle_demo_validacion()
                else:
                    print("❌ Opción inválida. Intenta de nuevo.")

                if option != "0":
                    self.pause()

        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")