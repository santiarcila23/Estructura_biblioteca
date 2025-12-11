from src.ui.usuario_menu import UsuarioMenu

def main():
    try:
        menu = UsuarioMenu()
        menu.run()
    except KeyboardInterrupt:
        print("\n👋 Sistema interrumpido por el usuario")
    except ImportError as e:
        print(f"❌ Error al importar módulos: {e}")
        print("💡 Asegúrate de que la estructura de carpetas esté correcta")
    except Exception as e:
        print(f"❌ Error inesperado al iniciar el sistema: {e}")

if __name__ == "__main__":
    main()