import os
import random
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Añadimos la raíz del proyecto para importar los módulos propios
RUTA_RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if RUTA_RAIZ not in sys.path:
    sys.path.insert(0, RUTA_RAIZ)

from algoritmos import (
    busqueda_binaria_iter,
    busqueda_binaria_rec,
    busqueda_secuencial,
    ordenar_insercion_array,
    quicksort_array,
)
from cancion import Cancion
from estructuras import ListaDoble

CARPETA_GRAFICAS = os.path.join(os.path.dirname(__file__), "graficas")
TAMANOS_BASE = [500, 1000, 2000, 4000, 8000]


def asegurar_carpeta_graficas() -> None:
    """Crea la carpeta eficiencia/graficas si todavía no existe."""
    if not os.path.isdir(CARPETA_GRAFICAS):
        os.makedirs(CARPETA_GRAFICAS)


def _clave_duracion(cancion: Cancion) -> int:
    return cancion.duracion


def _media(valores: list) -> float:
    """Calcula la media aritmética de una lista de tiempos."""
    total = 0.0
    i = 0
    while i < len(valores):
        total = total + valores[i]
        i = i + 1
    return total / len(valores)


def generar_canciones_ordenadas_id(n: int, rng: random.Random) -> list:
    """Genera n canciones con ids ordenados (C00000, C00001, ...) y duraciones aleatorias."""
    canciones = []
    i = 0
    while i < n:
        cid = "C" + str(i).zfill(5)
        titulo = "Cancion " + str(i)
        artista = "Artista " + str(rng.randint(1, 50))
        duracion = rng.randint(60, 420)
        canciones.append(Cancion(cid, titulo, artista, duracion))
        i = i + 1
    return canciones


def generar_duraciones(n: int, caso: str, rng: random.Random) -> list:
    """Genera una lista de n canciones según el caso: aleatorio, ordenado o inverso."""
    canciones = []
    i = 0
    while i < n:
        cid = "C" + str(i).zfill(5)
        if caso == "ordenado":
            duracion = i
        elif caso == "inverso":
            duracion = n - i
        else:
            duracion = rng.randint(1, n * 2)
        canciones.append(Cancion(cid, "Titulo " + str(i), "Artista", duracion))
        i = i + 1
    return canciones


def construir_lista_doble(canciones: list) -> ListaDoble:
    """Copia las canciones en una ListaDoble nueva conservando el orden."""
    lista = ListaDoble()
    i = 0
    while i < len(canciones):
        lista.insertar_final(canciones[i])
        i = i + 1
    return lista


def _imprimir_tabla_cabecera(titulo: str, columnas: list) -> None:
    print("")
    print("=" * 78)
    print(titulo)
    print("=" * 78)
    linea = ""
    i = 0
    while i < len(columnas):
        linea = linea + columnas[i]
        i = i + 1
    print(linea)
    print("-" * 78)


# =============================================================================
# EXPERIMENTO 1: Búsqueda secuencial vs binaria (iterativa y recursiva)
# =============================================================================


def experimento_1_busquedas() -> None:
    rng = random.Random(42)
    num_busquedas = 1000
    repeticiones = 5

    t_sec = []
    t_bin_iter = []
    t_bin_rec = []

    _imprimir_tabla_cabecera(
        "EXPERIMENTO 1: Búsqueda secuencial vs binaria (media de 1.000 búsquedas)",
        [
            f"{'n':>7}",
            f"{'Sec (ms)':>14}",
            f"{'BinIter (ms)':>15}",
            f"{'BinRec (ms)':>15}",
            f"{'Ratio Sec':>12}",
            f"{'Ratio BinI':>12}",
        ],
    )

    idx = 0
    while idx < len(TAMANOS_BASE):
        n = TAMANOS_BASE[idx]
        catalogo = generar_canciones_ordenadas_id(n, rng)

        # Mitad IDs existentes (aleatorios) y mitad inexistentes
        consultas = []
        k = 0
        while k < num_busquedas:
            if k % 2 == 0:
                pos = rng.randint(0, n - 1)
                consultas.append(catalogo[pos].id)
            else:
                consultas.append("X" + str(rng.randint(0, n)).zfill(5))
            k = k + 1

        tiempos_s = []
        tiempos_bi = []
        tiempos_br = []
        r = 0
        while r < repeticiones:
            inicio = time.perf_counter()
            j = 0
            while j < len(consultas):
                busqueda_secuencial(catalogo, consultas[j])
                j = j + 1
            tiempos_s.append((time.perf_counter() - inicio) * 1000.0)

            inicio = time.perf_counter()
            j = 0
            while j < len(consultas):
                busqueda_binaria_iter(catalogo, consultas[j])
                j = j + 1
            tiempos_bi.append((time.perf_counter() - inicio) * 1000.0)

            fin_cat = len(catalogo) - 1
            inicio = time.perf_counter()
            j = 0
            while j < len(consultas):
                busqueda_binaria_rec(catalogo, consultas[j], 0, fin_cat)
                j = j + 1
            tiempos_br.append((time.perf_counter() - inicio) * 1000.0)
            r = r + 1

        ms_s = _media(tiempos_s)
        ms_bi = _media(tiempos_bi)
        ms_br = _media(tiempos_br)
        t_sec.append(ms_s)
        t_bin_iter.append(ms_bi)
        t_bin_rec.append(ms_br)

        if idx == 0:
            ratio_s = "-"
            ratio_bi = "-"
        else:
            ratio_s = f"{ms_s / t_sec[idx - 1]:.2f}x"
            ratio_bi = f"{ms_bi / t_bin_iter[idx - 1]:.2f}x"

        print(
            f"{n:>7}{ms_s:>14.3f}{ms_bi:>15.3f}{ms_br:>15.3f}{ratio_s:>12}{ratio_bi:>12}"
        )
        idx = idx + 1

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    ax1.plot(TAMANOS_BASE, t_sec, marker="o", label="Secuencial O(n)")
    ax1.plot(TAMANOS_BASE, t_bin_iter, marker="s", label="Binaria iterativa O(log n)")
    ax1.plot(TAMANOS_BASE, t_bin_rec, marker="^", label="Binaria recursiva O(log n)")
    ax1.set_title("Escala lineal (1.000 búsquedas)")
    ax1.set_xlabel("Tamaño del catálogo (n)")
    ax1.set_ylabel("Tiempo medio (ms)")
    ax1.grid(True, linestyle="--", alpha=0.5)
    ax1.legend()

    ax2.plot(TAMANOS_BASE, t_bin_iter, marker="s", color="tab:orange", label="Binaria iterativa")
    ax2.plot(TAMANOS_BASE, t_bin_rec, marker="^", color="tab:green", label="Binaria recursiva")
    ax2.set_title("Detalle búsqueda binaria (1.000 búsquedas)")
    ax2.set_xlabel("Tamaño del catálogo (n)")
    ax2.set_ylabel("Tiempo medio (ms)")
    ax2.grid(True, linestyle="--", alpha=0.5)
    ax2.legend()

    fig.suptitle("Experimento 1: Búsqueda secuencial vs binaria en el catálogo")
    fig.tight_layout()
    ruta = os.path.join(CARPETA_GRAFICAS, "exp1_busqueda_secuencial_vs_binaria.png")
    fig.savefig(ruta, dpi=140)
    plt.close(fig)
    print("Gráfica guardada en:", ruta)


# =============================================================================
# EXPERIMENTO 2: Inserción vs Mergesort sobre ListaDoble
# =============================================================================


def experimento_2_ordenacion_lista() -> None:
    rng = random.Random(42)
    casos = ["aleatorio", "ordenado", "inverso"]
    titulos = {
        "aleatorio": "Datos aleatorios",
        "ordenado": "Ya ordenados",
        "inverso": "Orden inverso",
    }
    repeticiones = 3
    resultados = {}

    c = 0
    while c < len(casos):
        caso = casos[c]
        tiempos_ins = []
        tiempos_merge = []

        _imprimir_tabla_cabecera(
            f"EXPERIMENTO 2 ({titulos[caso]}): Inserción vs Mergesort en ListaDoble",
            [
                f"{'n':>7}",
                f"{'Inserción (ms)':>16}",
                f"{'Merge (ms)':>14}",
                f"{'Ratio Ins':>12}",
                f"{'Ratio Merge':>14}",
            ],
        )

        idx = 0
        while idx < len(TAMANOS_BASE):
            n = TAMANOS_BASE[idx]
            datos_base = generar_duraciones(n, caso, rng)

            m_ins = []
            m_merge = []
            r = 0
            while r < repeticiones:
                lista_ins = construir_lista_doble(datos_base)
                inicio = time.perf_counter()
                lista_ins.ordenar_insercion(_clave_duracion)
                m_ins.append((time.perf_counter() - inicio) * 1000.0)

                lista_merge = construir_lista_doble(datos_base)
                inicio = time.perf_counter()
                lista_merge.ordenar_merge(_clave_duracion)
                m_merge.append((time.perf_counter() - inicio) * 1000.0)
                r = r + 1

            ms_ins = _media(m_ins)
            ms_merge = _media(m_merge)
            tiempos_ins.append(ms_ins)
            tiempos_merge.append(ms_merge)

            if idx == 0:
                ratio_i = "-"
                ratio_m = "-"
            else:
                ratio_i = f"{ms_ins / tiempos_ins[idx - 1]:.2f}x"
                ratio_m = f"{ms_merge / tiempos_merge[idx - 1]:.2f}x"

            print(f"{n:>7}{ms_ins:>16.3f}{ms_merge:>14.3f}{ratio_i:>12}{ratio_m:>14}")
            idx = idx + 1

        resultados[caso] = (tiempos_ins, tiempos_merge)
        c = c + 1

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    c = 0
    while c < len(casos):
        caso = casos[c]
        ax = axes[c]
        tiempos_ins, tiempos_merge = resultados[caso]
        ax.plot(TAMANOS_BASE, tiempos_ins, marker="o", label="Inserción (F2)")
        ax.plot(TAMANOS_BASE, tiempos_merge, marker="s", label="Mergesort (F3/D5)")
        ax.set_title(titulos[caso])
        ax.set_xlabel("Tamaño de la lista (n)")
        ax.set_ylabel("Tiempo medio (ms)")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()
        c = c + 1

    fig.suptitle("Experimento 2: Inserción vs Mergesort sobre ListaDoble")
    fig.tight_layout()
    ruta = os.path.join(CARPETA_GRAFICAS, "exp2_insercion_vs_merge_lista.png")
    fig.savefig(ruta, dpi=140)
    plt.close(fig)
    print("Gráfica guardada en:", ruta)


# =============================================================================
# EXPERIMENTO 3: D1 recursiva vs iterativa y límite de recursión
# =============================================================================


def experimento_3_d1_rec_vs_iter() -> None:
    rng = random.Random(42)
    limite = sys.getrecursionlimit()
    repeticiones = 15

    # Buscamos con precisión el primer tamaño n donde falla duracion_total_rec
    n_fallo = None
    n_prueba = limite - 150
    if n_prueba < 1:
        n_prueba = 1
    while n_prueba <= limite + 100:
        datos_tmp = generar_canciones_ordenadas_id(n_prueba, rng)
        lista_tmp = construir_lista_doble(datos_tmp)
        try:
            lista_tmp.duracion_total_rec()
        except RecursionError:
            n_fallo = n_prueba
            break
        n_prueba = n_prueba + 1

    print("")
    print("=" * 78)
    print(f"EXPERIMENTO 3: D1 recursiva vs iterativa (sys.getrecursionlimit() = {limite})")
    print("=" * 78)
    if n_fallo is not None:
        print(f"Límite exacto observado: duracion_total_rec() funciona hasta n = {n_fallo - 1}")
        print(f"Primer tamaño que lanza RecursionError: n = {n_fallo}")
    else:
        print("No se alcanzó RecursionError en el rango probado.")

    candidatos = [100, 200, 300, 400, 500, 600, 700, 800, 900]
    tamanos = []
    i = 0
    while i < len(candidatos):
        if n_fallo is None or candidatos[i] < n_fallo:
            tamanos.append(candidatos[i])
        i = i + 1
    if n_fallo is not None and n_fallo - 1 > tamanos[len(tamanos) - 1]:
        tamanos.append(n_fallo - 1)

    t_rec = []
    t_iter = []
    print("-" * 78)
    print(f"{'n':>7}{'Rec (µs)':>16}{'Iter (µs)':>14}{'Rec / Iter':>14}")
    print("-" * 78)

    idx = 0
    while idx < len(tamanos):
        n = tamanos[idx]
        datos = generar_canciones_ordenadas_id(n, rng)
        lista = construir_lista_doble(datos)

        m_rec = []
        m_iter = []
        r = 0
        while r < repeticiones:
            inicio = time.perf_counter()
            lista.duracion_total_rec()
            m_rec.append((time.perf_counter() - inicio) * 1000000.0)

            inicio = time.perf_counter()
            lista.duracion_total_iter()
            m_iter.append((time.perf_counter() - inicio) * 1000000.0)
            r = r + 1

        us_rec = _media(m_rec)
        us_iter = _media(m_iter)
        t_rec.append(us_rec)
        t_iter.append(us_iter)
        print(f"{n:>7}{us_rec:>16.2f}{us_iter:>14.2f}{us_rec / us_iter:>13.2f}x")
        idx = idx + 1

    # Mostramos también cómo la iterativa sigue funcionando en tamaños grandes
    tamanos_extra = [2000, 4000, 8000]
    print("-" * 78)
    print("Tamaños donde solo la versión iterativa funciona:")
    idx = 0
    while idx < len(tamanos_extra):
        n = tamanos_extra[idx]
        datos = generar_canciones_ordenadas_id(n, rng)
        lista = construir_lista_doble(datos)
        m_iter = []
        r = 0
        while r < 5:
            inicio = time.perf_counter()
            lista.duracion_total_iter()
            m_iter.append((time.perf_counter() - inicio) * 1000000.0)
            r = r + 1
        print(f"{n:>7}{'RecursionError':>16}{_media(m_iter):>14.2f}{'-':>14}")
        idx = idx + 1

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    ax.plot(tamanos, t_rec, marker="o", label="duracion_total_rec (recursiva)")
    ax.plot(tamanos, t_iter, marker="s", label="duracion_total_iter (iterativa)")
    if n_fallo is not None:
        ax.axvline(
            n_fallo,
            color="tab:red",
            linestyle="--",
            label=f"RecursionError en n = {n_fallo}",
        )
    ax.set_title(f"Experimento 3: D1 recursiva vs iterativa (límite = {limite})")
    ax.set_xlabel("Tamaño de la lista (n)")
    ax.set_ylabel("Tiempo medio (µs)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    ruta = os.path.join(CARPETA_GRAFICAS, "exp3_d1_rec_vs_iter.png")
    fig.savefig(ruta, dpi=140)
    plt.close(fig)
    print("Gráfica guardada en:", ruta)


# =============================================================================
# EXPERIMENTO 4: Insertar en medio (ListaDoble vs list.insert de Python)
# =============================================================================


def experimento_4_insertar_en_medio() -> None:
    rng = random.Random(42)
    tamanos = [500, 1000, 2000, 4000, 8000, 16000, 32000]
    inserciones = 600
    repeticiones = 10

    t_lista_doble = []
    t_python_list = []

    _imprimir_tabla_cabecera(
        "EXPERIMENTO 4: Insertar en medio (600 inserciones, media por inserción en µs)",
        [
            f"{'n':>7}",
            f"{'ListaDoble (µs)':>18}",
            f"{'list.insert (µs)':>19}",
            f"{'Ratio LD':>12}",
            f"{'Ratio list':>13}",
        ],
    )

    idx = 0
    while idx < len(tamanos):
        n = tamanos[idx]
        datos_base = generar_canciones_ordenadas_id(n, rng)
        nueva = Cancion("C99999", "Extra", "Artista", 180)
        mitad = n // 2

        m_ld = []
        m_py = []
        r = 0
        while r < repeticiones:
            # Preparamos la ListaDoble y obtenemos la referencia al nodo central
            lista_ld = construir_lista_doble(datos_base)
            nodo_medio = lista_ld.primero
            pasos = 0
            while pasos < mitad:
                nodo_medio = nodo_medio.sig
                pasos = pasos + 1

            # Medimos únicamente insertar_despues teniendo ya la referencia
            inicio = time.perf_counter()
            k = 0
            while k < inserciones:
                lista_ld.insertar_despues(nodo_medio, nueva)
                k = k + 1
            us_ld = ((time.perf_counter() - inicio) * 1000000.0) / inserciones
            m_ld.append(us_ld)

            # Preparamos copia de la list de Python y medimos insert(n // 2, x)
            lista_py = list(datos_base)
            inicio = time.perf_counter()
            k = 0
            while k < inserciones:
                lista_py.insert(mitad, nueva)
                k = k + 1
            us_py = ((time.perf_counter() - inicio) * 1000000.0) / inserciones
            m_py.append(us_py)
            r = r + 1

        avg_ld = _media(m_ld)
        avg_py = _media(m_py)
        t_lista_doble.append(avg_ld)
        t_python_list.append(avg_py)

        if idx == 0:
            ratio_ld = "-"
            ratio_py = "-"
        else:
            ratio_ld = f"{avg_ld / t_lista_doble[idx - 1]:.2f}x"
            ratio_py = f"{avg_py / t_python_list[idx - 1]:.2f}x"

        print(f"{n:>7}{avg_ld:>18.3f}{avg_py:>19.3f}{ratio_ld:>12}{ratio_py:>13}")
        idx = idx + 1

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    ax.plot(tamanos, t_lista_doble, marker="o", label="ListaDoble.insertar_despues O(1)")
    ax.plot(tamanos, t_python_list, marker="s", label="list.insert(n // 2, x) O(n)")
    ax.set_title("Experimento 4: Insertar en medio (con referencia al nodo)")
    ax.set_xlabel("Tamaño inicial (n)")
    ax.set_ylabel("Tiempo medio por inserción (µs)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    ruta = os.path.join(CARPETA_GRAFICAS, "exp4_insertar_en_medio.png")
    fig.savefig(ruta, dpi=140)
    plt.close(fig)
    print("Gráfica guardada en:", ruta)


# =============================================================================
# EXPERIMENTO 5 (EXTRA): Quicksort vs Inserción sobre el catálogo (list)
# =============================================================================


def experimento_5_quicksort_vs_insercion_array() -> None:
    rng = random.Random(42)
    casos = ["aleatorio", "ordenado", "inverso"]
    titulos = {
        "aleatorio": "Datos aleatorios",
        "ordenado": "Ya ordenados",
        "inverso": "Orden inverso",
    }
    repeticiones = 3
    resultados = {}

    c = 0
    while c < len(casos):
        caso = casos[c]
        t_ins = []
        t_qs = []

        _imprimir_tabla_cabecera(
            f"EXPERIMENTO 5 EXTRA ({titulos[caso]}): Inserción (F1) vs Quicksort en array",
            [
                f"{'n':>7}",
                f"{'Inserción (ms)':>16}",
                f"{'Quicksort (ms)':>16}",
                f"{'Ratio Ins':>12}",
                f"{'Ratio QS':>12}",
            ],
        )

        idx = 0
        while idx < len(TAMANOS_BASE):
            n = TAMANOS_BASE[idx]
            datos_base = generar_duraciones(n, caso, rng)

            m_ins = []
            m_qs = []
            r = 0
            while r < repeticiones:
                copia_ins = list(datos_base)
                inicio = time.perf_counter()
                ordenar_insercion_array(copia_ins, _clave_duracion)
                m_ins.append((time.perf_counter() - inicio) * 1000.0)

                copia_qs = list(datos_base)
                inicio = time.perf_counter()
                quicksort_array(copia_qs, _clave_duracion)
                m_qs.append((time.perf_counter() - inicio) * 1000.0)
                r = r + 1

            ms_ins = _media(m_ins)
            ms_qs = _media(m_qs)
            t_ins.append(ms_ins)
            t_qs.append(ms_qs)

            if idx == 0:
                ratio_i = "-"
                ratio_q = "-"
            else:
                ratio_i = f"{ms_ins / t_ins[idx - 1]:.2f}x"
                ratio_q = f"{ms_qs / t_qs[idx - 1]:.2f}x"

            print(f"{n:>7}{ms_ins:>16.3f}{ms_qs:>16.3f}{ratio_i:>12}{ratio_q:>12}")
            idx = idx + 1

        resultados[caso] = (t_ins, t_qs)
        c = c + 1

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    c = 0
    while c < len(casos):
        caso = casos[c]
        ax = axes[c]
        t_ins, t_qs = resultados[caso]
        ax.plot(TAMANOS_BASE, t_ins, marker="o", label="Inserción array (F1)")
        ax.plot(TAMANOS_BASE, t_qs, marker="s", label="Quicksort array (Extra)")
        ax.set_title(titulos[caso])
        ax.set_xlabel("Tamaño del catálogo (n)")
        ax.set_ylabel("Tiempo medio (ms)")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()
        c = c + 1

    fig.suptitle("Experimento 5 (Extra): Quicksort vs Inserción sobre array (catálogo)")
    fig.tight_layout()
    ruta = os.path.join(CARPETA_GRAFICAS, "exp5_quicksort_vs_insercion_array.png")
    fig.savefig(ruta, dpi=140)
    plt.close(fig)
    print("Gráfica guardada en:", ruta)


def main() -> None:
    asegurar_carpeta_graficas()
    experimento_1_busquedas()
    experimento_2_ordenacion_lista()
    experimento_3_d1_rec_vs_iter()
    experimento_4_insertar_en_medio()
    experimento_5_quicksort_vs_insercion_array()


if __name__ == "__main__":
    main()
