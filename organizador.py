import os
import shutil
import sys
from pathlib import Path

# Mapeo de extensiones a categorías
CATEGORIAS = {
    'imagenes': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.tiff'},
    'documentos': {'.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx', '.odt', '.rtf', '.csv'},
    'videos': {'.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'}
}

def organizar_archivos(ruta_directorio):
    directorio = Path(ruta_directorio).resolve()
    script_path = Path(__file__).resolve()
    
    if not directorio.is_dir():
        print(f"❌ El directorio {ruta_directorio} no existe o no es un directorio válido.")
        return

    archivos_organizados = 0
    archivos_ignorados = 0

    for archivo in directorio.iterdir():
        # Ignorar el propio script y directorios
        if archivo == script_path or not archivo.is_file():
            continue
            
        extension = archivo.suffix.lower()
        categoria_encontrada = None
        
        for categoria, extensiones in CATEGORIAS.items():
            if extension in extensiones:
                categoria_encontrada = categoria
                break
        
        if categoria_encontrada:
            carpeta_destino = directorio / categoria_encontrada
            carpeta_destino.mkdir(exist_ok=True)
            destino = carpeta_destino / archivo.name
            
            # Evitar sobrescribir archivos con el mismo nombre
            if destino.exists():
                nombre_base = archivo.stem
                ext = archivo.suffix
                contador = 1
                while destino.exists():
                    destino = carpeta_destino / f"{nombre_base}_{contador}{ext}"
                    contador += 1
            
            try:
                shutil.move(str(archivo), str(destino))
                print(f"✓ {archivo.name} -> {carpeta_destino.name}/")
                archivos_organizados += 1
            except Exception as e:
                print(f"✗ Error al mover {archivo.name}: {e}")
                archivos_ignorados += 1
        else:
            archivos_ignorados += 1

    print(f"\n✅ Resumen: {archivos_organizados} archivos organizados, {archivos_ignorados} ignorados.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        ruta = sys.argv[1]
    else:
        home = Path.home()
        # Soporte para Windows y Linux
        ruta = home / "Downloads"
        if not ruta.exists():
            ruta = home / "Descargas"
            
    print(f"📂 Organizando archivos en: {ruta}")
    organizar_archivos(ruta)
