import shutil
from pathlib import Path

def erradicar_objetivo(ruta):
    objetivo = Path(ruta)
    
    if not objetivo.exists():
        return False

    try:
        if objetivo.is_file():
            objetivo.unlink()
            return True
        elif objetivo.is_dir():
            shutil.rmtree(objetivo)
            return True
            
    except Exception as e:
        print(f"No se pudo borrar en {ruta}. Error: {e}")
        return False

def buscar_en_todos_los_usuarios(nombre_objetivo):
    directorio_usuarios = Path("C:/Users")
    archivos_borrados = 0
    
    for carpeta_usuario in directorio_usuarios.iterdir():
        if carpeta_usuario.is_dir():
            ruta_a_borrar = carpeta_usuario / "Desktop" / nombre_objetivo
            
            if erradicar_objetivo(ruta_a_borrar):
                print(f"Eliminado en usuario '{carpeta_usuario.name}' -> Ruta: {ruta_a_borrar}")
                archivos_borrados += 1

    if archivos_borrados > 0:
        print("Ningun otro usuario contiene el archivo especificado.")
    else:
        print("Ningun usuario contiene el archivo especificado.")

nombre_del_elemento = "20250065.pkt"
buscar_en_todos_los_usuarios(nombre_del_elemento)