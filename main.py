import csv
import sys

from algoritmos import ordenar_insercion_array
from cancion import Cancion
from reproductor import Reproductor


def cargar_catalogo(ruta_csv: str) -> list:
    """Lee un fichero CSV en UTF-8 separado por ';' y devuelve la lista de Cancion."""
    catalogo = []
    with open(ruta_csv, mode="r", encoding="utf-8", newline="") as fichero:
        lector = csv.DictReader(fichero, delimiter=";")
        cabeceras = lector.fieldnames
        if cabeceras is None:
            raise ValueError("El fichero de catálogo está vacío o sin cabecera")
        requeridas = ("id", "titulo", "artista", "duracion")
        for columna in requeridas:
            if columna not in cabeceras:
                raise ValueError(f"Falta la columna obligatoria '{columna}' en el catálogo")

        num_linea = 1
        for fila in lector:
            num_linea = num_linea + 1
            if fila is None:
                continue
            raw_id = fila.get("id")
            raw_titulo = fila.get("titulo")
            raw_artista = fila.get("artista")
            raw_duracion = fila.get("duracion")

            # Ignoramos posibles líneas completamente vacías al final del CSV
            if (
                (raw_id is None or raw_id.strip() == "")
                and (raw_titulo is None or raw_titulo.strip() == "")
                and (raw_artista is None or raw_artista.strip() == "")
                and (raw_duracion is None or raw_duracion.strip() == "")
            ):
                continue

            try:
                if raw_duracion is None:
                    duracion = -1
                else:
                    duracion = int(raw_duracion.strip())
                cancion = Cancion(raw_id, raw_titulo, raw_artista, duracion)
                catalogo.append(cancion)
            except ValueError as error:
                print(f"Error en catálogo (línea {num_linea}): {error}")

    return catalogo


def ejecutar_comandos(reproductor: Reproductor, ruta_comandos: str) -> None:
    """Lee el fichero de comandos en UTF-8 línea a línea y los ejecuta."""
    with open(ruta_comandos, mode="r", encoding="utf-8") as fichero:
        for linea in fichero:
            linea_limpia = linea.strip()
            if linea_limpia == "":
                continue
            try:
                # Reproductor.ejecutar ya imprime '> {linea}' antes de la respuesta
                reproductor.ejecutar(linea_limpia)
            except Exception as error:
                print(f"Error al ejecutar '{linea_limpia}': {error}")


def main() -> None:
    """Punto de entrada por consola: python main.py catalogo.csv comandos.txt."""
    if len(sys.argv) != 3:
        print("Uso: python main.py catalogo.csv comandos.txt")
        return

    ruta_catalogo = sys.argv[1]
    ruta_comandos = sys.argv[2]

    try:
        catalogo = cargar_catalogo(ruta_catalogo)
    except OSError as error:
        print(f"Error al leer el catálogo '{ruta_catalogo}': {error}")
        return
    except ValueError as error:
        print(f"Error en el catálogo '{ruta_catalogo}': {error}")
        return

    ordenar_insercion_array(catalogo, lambda c: c.id)
    reproductor = Reproductor(catalogo)

    try:
        ejecutar_comandos(reproductor, ruta_comandos)
    except OSError as error:
        print(f"Error al leer los comandos '{ruta_comandos}': {error}")
        return


if __name__ == "__main__":
    main()
