import os

ruta = r"C:\Users\David Siliezar\Desktop\Perfil_de_inglés.docx"

if os.path.exists(ruta):
    print("¡Archivo encontrado, Mor! Eliminando...")
    os.remove(ruta)  
    print("Archivo borrado con éxito.")
else:
    print("¡Archivo no encontrado, Mor! Revisa la ruta.")

