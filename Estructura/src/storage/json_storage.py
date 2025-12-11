import json
import os

class JSONStorage:
    def __init__(self, file_path="data/usuarios.json"):
        self.file_path = file_path
        self._ensure_data_directory()

    def _ensure_data_directory(self):
        data_dir = os.path.dirname(self.file_path)
        if data_dir and not os.path.exists(data_dir):
            os.makedirs(data_dir)

    def load_usuarios(self):
        if not os.path.exists(self.file_path):
            print(f"📂 Archivo {self.file_path} no existe, creando uno nuevo...")
            return []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                usuarios = []

                for usuario_data in data:
                    tipo = usuario_data.get('tipo')

                    if tipo == "Estudiante":
                        from ..models.estudiante import Estudiante
                        usuario = Estudiante("", "", "", "", 0)
                        usuario.from_dict(usuario_data)

                    elif tipo == "Profesor":
                        from ..models.profesor import Profesor
                        usuario = Profesor("", "", "", "")
                        usuario.from_dict(usuario_data)

                    elif tipo == "Investigador":
                        from ..models.investigador import Investigador
                        usuario = Investigador("", "", "", "")
                        usuario.from_dict(usuario_data)

                    elif tipo == "Usuario Público":
                        from ..models.usuario_publico import UsuarioPublico
                        usuario = UsuarioPublico("", "", "")
                        usuario.from_dict(usuario_data)

                    else:
                        continue

                    usuarios.append(usuario)

                print(f"📂 Cargados {len(usuarios)} usuarios desde {self.file_path}")
                return usuarios

        except json.JSONDecodeError:
            print(f"❌ Error al leer {self.file_path}, archivo JSON corrupto.")
            backup_file = f"{self.file_path}.backup"
            try:
                os.rename(self.file_path, backup_file)
                print(f"💾 Archivo corrupto guardado como {backup_file}")
            except:
                pass
            return []
        except Exception as e:
            print(f"❌ Error inesperado al cargar usuarios: {e}")
            return []

    def save_usuarios(self, usuarios):
        try:
            self._ensure_data_directory()

            data = [usuario.to_dict() for usuario in usuarios]

            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=2, ensure_ascii=False)

            print(f"💾 {len(usuarios)} usuarios guardados en {self.file_path}")
            return True

        except Exception as e:
            print(f"❌ Error al guardar usuarios: {e}")
            return False

    def file_exists(self):
        return os.path.exists(self.file_path)

    def get_file_info(self):
        if not self.file_exists():
            return {"exists": False}

        try:
            stat = os.stat(self.file_path)
            return {
                "exists": True,
                "size": stat.st_size,
                "modified": stat.st_mtime,
                "path": self.file_path
            }
        except Exception as e:
            return {"exists": True, "error": str(e)}