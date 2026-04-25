from pathlib import Path
import shutil

def recibir_carpeta(carpeta):
    ruta = Path.home() / carpeta
    if ruta.exists():
        for archivo in ruta.iterdir():
            if archivo.is_file() and archivo.suffix.lower() == ".pdf":
                mover_archivo(ruta, archivo)

        else:
            print("Nada que mover")
    else:
        print("Carpeta No existe")

def mover_archivo(ruta, archivo):
    nombre = archivo.name.lower()
    movido = False

    for carpeta_destino, palabras in reglas.items():
        if any(palabra in nombre for palabra in palabras):

            destino = ruta / carpeta_destino
            destino.mkdir(exist_ok=True)

            shutil.move(str(archivo), str(destino / archivo.name))

            print(f"{archivo.name} --> {carpeta_destino}")
            movido = True
            break

    if not movido:
        destino = ruta / "Otros"
        destino.mkdir(exist_ok=True)

        shutil.move(str(archivo), str(destino / archivo.name))
        print(f"{archivo.name} → Otros")


reglas = {
    "Facturas": ["factura", "invoice"],
    "CVs": ["cv", "curriculum"],
    "Contratos": ["contrato"]
}

if __name__ == "__main__":
    recibir_carpeta("Desktop/test_docs")
