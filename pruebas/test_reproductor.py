import csv
import io
import os
import sys
import unittest

# Añadimos la raíz del proyecto al path para poder importar los módulos
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)

try:
    import algoritmos
except Exception:
    algoritmos = None

try:
    import cancion
except Exception:
    cancion = None

try:
    import estructuras
except Exception:
    estructuras = None

import reproductor
from reproductor import Reproductor


# ---------------------------------------------------------------------------
# Implementaciones locales de respaldo SOLO para poder ejecutar estas pruebas
# antes de que los demás módulos del equipo estén fusionados en esta rama.
# Cuando cancion.py, estructuras.py y algoritmos.py ya están implementados,
# se utilizan directamente las implementaciones reales del equipo.
# ---------------------------------------------------------------------------


class _CancionRespaldo:
    def __init__(self, id: str, titulo: str, artista: str, duracion: int):
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

    def __str__(self) -> str:
        horas = self.duracion // 3600
        if horas > 0:
            minutos = (self.duracion % 3600) // 60
            segs = self.duracion % 60
            dur = f"{horas}:{minutos:02d}:{segs:02d}"
        else:
            minutos = self.duracion // 60
            segs = self.duracion % 60
            dur = f"{minutos}:{segs:02d}"
        return f"{self.id} {self.titulo} - {self.artista} ({dur})"


class _NodoSimple:
    def __init__(self, dato, sig=None):
        self.dato = dato
        self.sig = sig


class _PilaRespaldo:
    def __init__(self):
        self._cima = None

    def es_vacia(self) -> bool:
        return self._cima is None

    def apilar(self, x) -> None:
        self._cima = _NodoSimple(x, self._cima)

    def desapilar(self):
        if self.es_vacia():
            raise IndexError("Pila vacía")
        valor = self._cima.dato
        self._cima = self._cima.sig
        return valor

    def cima(self):
        if self.es_vacia():
            raise IndexError("Pila vacía")
        return self._cima.dato


class _ColaRespaldo:
    def __init__(self):
        self._frente = None
        self._final = None
        self._n = 0

    def es_vacia(self) -> bool:
        return self._n == 0

    def __len__(self) -> int:
        return self._n

    def encolar(self, x) -> None:
        nuevo = _NodoSimple(x)
        if self.es_vacia():
            self._frente = nuevo
        else:
            self._final.sig = nuevo
        self._final = nuevo
        self._n += 1

    def desencolar(self):
        if self.es_vacia():
            raise IndexError("Cola vacía")
        valor = self._frente.dato
        self._frente = self._frente.sig
        if self._frente is None:
            self._final = None
        self._n -= 1
        return valor

    def frente(self):
        if self.es_vacia():
            raise IndexError("Cola vacía")
        return self._frente.dato


class _NodoRespaldo:
    def __init__(self, dato):
        self.dato = dato
        self.ant = None
        self.sig = None


class _ListaDobleRespaldo:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0

    def es_vacia(self) -> bool:
        return self.n == 0

    def __len__(self) -> int:
        return self.n

    def insertar_final(self, dato):
        nuevo = _NodoRespaldo(dato)
        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo
        else:
            nuevo.ant = self.ultimo
            self.ultimo.sig = nuevo
            self.ultimo = nuevo
        self.n += 1
        return nuevo

    def insertar_despues(self, nodo, dato):
        if self.primero is None:
            if nodo is not None:
                raise ValueError("La lista está vacía")
            return self.insertar_final(dato)
        if nodo is None:
            raise ValueError("Nodo no válido")
        nuevo = _NodoRespaldo(dato)
        if nodo is self.ultimo:
            nuevo.ant = self.ultimo
            self.ultimo.sig = nuevo
            self.ultimo = nuevo
        else:
            nuevo.ant = nodo
            nuevo.sig = nodo.sig
            nodo.sig.ant = nuevo
            nodo.sig = nuevo
        self.n += 1
        return nuevo

    def insertar_en(self, i: int, dato):
        if i < 0 or i > self.n:
            raise IndexError("Índice fuera de rango")
        if i == self.n:
            return self.insertar_final(dato)
        if i == 0:
            nuevo = _NodoRespaldo(dato)
            nuevo.sig = self.primero
            self.primero.ant = nuevo
            self.primero = nuevo
            self.n += 1
            return nuevo
        actual = self.primero
        for _ in range(i - 1):
            actual = actual.sig
        return self.insertar_despues(actual, dato)

    def eliminar(self, nodo) -> None:
        if self.primero is None:
            raise IndexError("Lista vacía")
        if nodo is self.primero and nodo is self.ultimo:
            self.primero = None
            self.ultimo = None
        elif nodo is self.primero:
            self.primero = nodo.sig
            self.primero.ant = None
        elif nodo is self.ultimo:
            self.ultimo = nodo.ant
            self.ultimo.sig = None
        else:
            nodo.ant.sig = nodo.sig
            nodo.sig.ant = nodo.ant
        nodo.ant = None
        nodo.sig = None
        self.n -= 1

    def buscar(self, id_cancion: str):
        actual = self.primero
        while actual is not None:
            if actual.dato.id == id_cancion:
                return actual
            actual = actual.sig
        return None

    def indice(self, nodo) -> int:
        actual = self.primero
        pos = 0
        while actual is not None:
            if actual is nodo:
                return pos
            actual = actual.sig
            pos += 1
        raise ValueError("El nodo no pertenece a la lista")

    def duracion_total_rec(self) -> int:
        return self._duracion_rec(self.primero)

    def _duracion_rec(self, nodo) -> int:
        if nodo is None:
            return 0
        return nodo.dato.duracion + self._duracion_rec(nodo.sig)

    def canciones_de(self, artista: str) -> list:
        res = []
        self._canciones_de_rec(self.primero, artista, res)
        return res

    def _canciones_de_rec(self, nodo, artista: str, res: list) -> None:
        if nodo is None:
            return
        if nodo.dato.artista == artista:
            res.append(nodo.dato.id)
        self._canciones_de_rec(nodo.sig, artista, res)

    def invertir(self) -> None:
        if self.primero is None or self.primero is self.ultimo:
            return
        self._invertir_rec(self.primero)
        aux = self.primero
        self.primero = self.ultimo
        self.ultimo = aux

    def _invertir_rec(self, nodo) -> None:
        if nodo is None:
            return
        sig = nodo.sig
        nodo.sig = nodo.ant
        nodo.ant = sig
        self._invertir_rec(sig)

    def ordenar_insercion(self, clave) -> None:
        if self.primero is None or self.primero.sig is None:
            return
        actual = self.primero.sig
        while actual is not None:
            sig = actual.sig
            if clave(actual.ant.dato) > clave(actual.dato):
                # Desenganchamos actual
                actual.ant.sig = actual.sig
                if actual.sig is not None:
                    actual.sig.ant = actual.ant
                else:
                    self.ultimo = actual.ant
                # Buscamos hacia atrás manteniendo estabilidad (estrictamente >)
                pos = actual.ant.ant
                while pos is not None and clave(pos.dato) > clave(actual.dato):
                    pos = pos.ant
                if pos is None:
                    actual.ant = None
                    actual.sig = self.primero
                    self.primero.ant = actual
                    self.primero = actual
                else:
                    actual.sig = pos.sig
                    actual.ant = pos
                    pos.sig.ant = actual
                    pos.sig = actual
            actual = sig

    def ordenar_merge(self, clave) -> None:
        if self.primero is None or self.primero.sig is None:
            return
        self.primero = self._merge_sort_rec(self.primero, clave)
        self.primero.ant = None
        actual = self.primero
        while actual.sig is not None:
            actual.sig.ant = actual
            actual = actual.sig
        self.ultimo = actual

    def _merge_sort_rec(self, cabeza, clave):
        if cabeza is None or cabeza.sig is None:
            return cabeza
        lento = cabeza
        rapido = cabeza.sig
        while rapido is not None and rapido.sig is not None:
            lento = lento.sig
            rapido = rapido.sig.sig
        mitad = lento.sig
        lento.sig = None
        izq = self._merge_sort_rec(cabeza, clave)
        der = self._merge_sort_rec(mitad, clave)
        return self._mezclar(izq, der, clave)

    def _mezclar(self, izq, der, clave):
        res = None
        fin = None
        while izq is not None and der is not None:
            if clave(izq.dato) <= clave(der.dato):
                nodo = izq
                izq = izq.sig
            else:
                nodo = der
                der = der.sig
            nodo.sig = None
            if res is None:
                res = nodo
                fin = nodo
            else:
                fin.sig = nodo
                fin = nodo
        resto = izq if izq is not None else der
        if res is None:
            return resto
        fin.sig = resto
        return res


def _busqueda_binaria_iter_respaldo(v: list, id_cancion: str):
    ini = 0
    fin = len(v) - 1
    while ini <= fin:
        mid = (ini + fin) // 2
        if v[mid].id == id_cancion:
            return v[mid]
        elif id_cancion < v[mid].id:
            fin = mid - 1
        else:
            ini = mid + 1
    return None


def _busqueda_binaria_rec_respaldo(v: list, id_cancion: str, ini: int, fin: int):
    if ini > fin:
        return None
    mid = (ini + fin) // 2
    if v[mid].id == id_cancion:
        return v[mid]
    elif id_cancion < v[mid].id:
        return _busqueda_binaria_rec_respaldo(v, id_cancion, ini, mid - 1)
    else:
        return _busqueda_binaria_rec_respaldo(v, id_cancion, mid + 1, fin)


def _ordenar_insercion_array_respaldo(v: list, clave) -> None:
    for i in range(1, len(v)):
        actual = v[i]
        j = i - 1
        while j >= 0 and clave(v[j]) > clave(actual):
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = actual


def _clave_id(c):
    return c.id


def _preparar_dependencias():
    """Devuelve (ClaseCancion, funcion_ordenar_catalogo) reales o de respaldo si son stubs."""
    clase_cancion = _CancionRespaldo
    if cancion is not None and hasattr(cancion, "Cancion"):
        prueba_c = cancion.Cancion("C000", "T", "A", 1)
        if hasattr(prueba_c, "id"):
            clase_cancion = cancion.Cancion

    usar_lista_real = False
    if estructuras is not None and hasattr(estructuras, "ListaDoble"):
        prueba_lista = estructuras.ListaDoble()
        if prueba_lista.es_vacia() is not None and hasattr(prueba_lista, "duracion_total_rec"):
            c_tmp = clase_cancion("C001", "T", "A", 10)
            prueba_lista.insertar_final(c_tmp)
            if prueba_lista.duracion_total_rec() is not None:
                usar_lista_real = True
    if not usar_lista_real:
        reproductor.ListaDoble = _ListaDobleRespaldo

    usar_pila_real = False
    if estructuras is not None and hasattr(estructuras, "Pila"):
        prueba_pila = estructuras.Pila()
        if prueba_pila.es_vacia() is not None:
            usar_pila_real = True
    if not usar_pila_real:
        reproductor.Pila = _PilaRespaldo

    usar_cola_real = False
    if estructuras is not None and hasattr(estructuras, "Cola"):
        prueba_cola = estructuras.Cola()
        if prueba_cola.es_vacia() is not None:
            usar_cola_real = True
    if not usar_cola_real:
        reproductor.Cola = _ColaRespaldo

    ordenar_arr = _ordenar_insercion_array_respaldo
    if algoritmos is not None and hasattr(algoritmos, "ordenar_insercion_array"):
        tmp_ord = [clase_cancion("C002", "B", "A", 1), clase_cancion("C001", "A", "A", 1)]
        algoritmos.ordenar_insercion_array(tmp_ord, _clave_id)
        if tmp_ord[0].id == "C001":
            ordenar_arr = algoritmos.ordenar_insercion_array

    if (
        algoritmos is None
        or not hasattr(algoritmos, "busqueda_binaria_iter")
        or algoritmos.busqueda_binaria_iter([clase_cancion("C001", "A", "A", 1)], "C001") is None
    ):
        reproductor.busqueda_binaria_iter = _busqueda_binaria_iter_respaldo

    if (
        algoritmos is None
        or not hasattr(algoritmos, "busqueda_binaria_rec")
        or algoritmos.busqueda_binaria_rec([clase_cancion("C001", "A", "A", 1)], "C001", 0, 0) is None
    ):
        reproductor.busqueda_binaria_rec = _busqueda_binaria_rec_respaldo

    return clase_cancion, ordenar_arr


class TestReproductor(unittest.TestCase):
    def setUp(self):
        self.dir_pruebas = os.path.dirname(__file__)
        self.clase_cancion, self.ordenar_arr = _preparar_dependencias()
        self.catalogo = self._cargar_catalogo(
            os.path.join(self.dir_pruebas, "catalogo_anexo_b.csv")
        )

    def _cargar_catalogo(self, ruta_csv: str) -> list:
        catalogo = []
        with open(ruta_csv, mode="r", encoding="utf-8") as f:
            lector = csv.DictReader(f, delimiter=";")
            for fila in lector:
                catalogo.append(
                    self.clase_cancion(
                        fila["id"],
                        fila["titulo"],
                        fila["artista"],
                        int(fila["duracion"]),
                    )
                )
        self.ordenar_arr(catalogo, _clave_id)
        return catalogo

    def _ejecutar_fichero(self, rep: Reproductor, nombre_comandos: str) -> str:
        ruta = os.path.join(self.dir_pruebas, nombre_comandos)
        salida = io.StringIO()
        stdout_anterior = sys.stdout
        sys.stdout = salida
        try:
            with open(ruta, mode="r", encoding="utf-8") as f:
                for linea in f:
                    rep.ejecutar(linea)
        finally:
            sys.stdout = stdout_anterior
        return salida.getvalue()

    def _ejecutar_lineas(self, rep: Reproductor, lineas: list) -> str:
        salida = io.StringIO()
        stdout_anterior = sys.stdout
        sys.stdout = salida
        try:
            for linea in lineas:
                rep.ejecutar(linea)
        finally:
            sys.stdout = stdout_anterior
        return salida.getvalue()

    def _leer_esperada(self, nombre_esperada: str) -> str:
        ruta = os.path.join(self.dir_pruebas, nombre_esperada)
        with open(ruta, mode="r", encoding="utf-8") as f:
            return f.read()

    def _ids_lista(self, rep: Reproductor) -> list:
        ids = []
        nodo = rep.lista.primero
        while nodo is not None:
            ids.append(nodo.dato.id)
            nodo = nodo.sig
        return ids

    def test_12_casos_plan_de_pruebas(self):
        for num in range(1, 13):
            etiqueta = f"{num:02d}"
            with self.subTest(caso=etiqueta):
                if etiqueta == "05":
                    rep = Reproductor(self.catalogo, deshacer_general=False)
                else:
                    rep = Reproductor(self.catalogo)
                obtenida = self._ejecutar_fichero(rep, f"comandos_{etiqueta}.txt")
                esperada = self._leer_esperada(f"esperada_{etiqueta}.txt")
                self.assertEqual(obtenida, esperada)

    def test_anexo_b_completo(self):
        rep = Reproductor(self.catalogo)
        obtenida = self._ejecutar_fichero(rep, "comandos_anexo_b.txt")
        esperada = self._leer_esperada("esperada_anexo_b.txt")
        self.assertEqual(obtenida, esperada)

    def test_ir_a_cancion_repetida_va_a_primera(self):
        rep = Reproductor(self.catalogo)
        self._ejecutar_lineas(
            rep,
            ["AGREGAR C002", "AGREGAR C007", "AGREGAR C002", "IR_A C007", "IR_A C002"],
        )
        self.assertIs(rep.actual, rep.lista.primero)
        self.assertEqual(rep.lista.indice(rep.actual), 0)

    def test_deshacer_cuando_lista_es_mas_corta(self):
        rep = Reproductor(self.catalogo)
        self._ejecutar_lineas(
            rep,
            ["AGREGAR C001", "AGREGAR C002", "AGREGAR C003", "SIGUIENTE", "SIGUIENTE", "ELIMINAR"],
        )
        # Quitamos el primer nodo para acortar la lista por debajo de pos=2 manteniendo actual válido (C002)
        rep.lista.eliminar(rep.lista.primero)
        salida = self._ejecutar_lineas(rep, ["DESHACER"])
        self.assertIn("Restaurada: C003 Norte y sur - Kilómetro Sur (3:47) en posición 2", salida)
        self.assertIs(rep.actual, rep.lista.primero)
        self.assertEqual(len(rep.lista), 2)

    def test_duracion_superior_a_una_hora(self):
        cancion_larga = self.clase_cancion("C900", "Sinfonía", "Orquesta", 3665)
        rep = Reproductor([cancion_larga])
        salida = self._ejecutar_lineas(rep, ["AGREGAR C900", "DURACION"])
        self.assertIn("Duración total: 1:01:05 (1 canciones)", salida)

    def test_errores_entrada_no_lanzan_excepcion(self):
        rep = Reproductor(self.catalogo)
        salida = self._ejecutar_lineas(
            rep,
            [
                "   ",
                "AGREGAR",
                "INSERTAR",
                "IR_A",
                "PEDIR",
                "BUSCAR_ARTISTA",
                "ORDENAR titulo",
                "ORDENAR bpm MERGE",
                "ORDENAR titulo QUICK",
                "HISTORIAL",
                "HISTORIAL abc",
                "HISTORIAL -2",
                "COMANDO_INVENTADO foo",
            ],
        )
        self.assertIn("Comando desconocido: COMANDO_INVENTADO", salida)

    def test_deshacer_general_agregar_e_insertar(self):
        rep = Reproductor(self.catalogo)
        self._ejecutar_lineas(rep, ["AGREGAR C002", "AGREGAR C007", "INSERTAR C001"])
        self.assertEqual(self._ids_lista(rep), ["C002", "C001", "C007"])

        s1 = self._ejecutar_lineas(rep, ["DESHACER"])
        self.assertIn("Deshecho INSERTAR: C001", s1)
        self.assertEqual(self._ids_lista(rep), ["C002", "C007"])

        s2 = self._ejecutar_lineas(rep, ["DESHACER"])
        self.assertIn("Deshecho AGREGAR: C007", s2)
        self.assertEqual(self._ids_lista(rep), ["C002"])
        self.assertEqual(rep.actual.dato.id, "C002")

        s3 = self._ejecutar_lineas(rep, ["DESHACER", "DESHACER"])
        self.assertIn("Deshecho AGREGAR: C002", s3)
        self.assertIn("Nada que deshacer", s3)
        self.assertTrue(rep.lista.es_vacia())
        self.assertIsNone(rep.actual)

    def test_deshacer_general_procesar_restaura_cola_y_lista(self):
        rep = Reproductor(self.catalogo)
        self._ejecutar_lineas(
            rep,
            ["AGREGAR C001", "PEDIR C002", "PEDIR C003", "PROCESAR", "PEDIR C004"],
        )
        self.assertEqual(self._ids_lista(rep), ["C001", "C002", "C003"])
        self.assertEqual(len(rep.peticiones), 1)

        s = self._ejecutar_lineas(rep, ["DESHACER"])
        self.assertIn("Deshecho PROCESAR: 2 peticiones devueltas a la cola", s)
        self.assertEqual(self._ids_lista(rep), ["C001"])
        self.assertEqual(len(rep.peticiones), 3)

        # Al procesar de nuevo deben salir en orden FIFO: C002, C003, C004
        self._ejecutar_lineas(rep, ["PROCESAR"])
        self.assertEqual(self._ids_lista(rep), ["C001", "C002", "C003", "C004"])

    def test_deshacer_general_invertir(self):
        rep = Reproductor(self.catalogo)
        self._ejecutar_lineas(
            rep,
            ["AGREGAR C001", "AGREGAR C002", "AGREGAR C003", "SIGUIENTE", "INVERTIR"],
        )
        self.assertEqual(self._ids_lista(rep), ["C003", "C002", "C001"])
        nodo_actual = rep.actual

        s = self._ejecutar_lineas(rep, ["DESHACER"])
        self.assertIn("Deshecho INVERTIR", s)
        self.assertEqual(self._ids_lista(rep), ["C001", "C002", "C003"])
        self.assertIs(rep.actual, nodo_actual)

    def test_deshacer_general_ordenar_conserva_orden_y_actual(self):
        rep = Reproductor(self.catalogo)
        self._ejecutar_lineas(
            rep,
            ["AGREGAR C007", "AGREGAR C004", "AGREGAR C008", "SIGUIENTE", "ORDENAR duracion MERGE"],
        )
        self.assertEqual(self._ids_lista(rep), ["C008", "C004", "C007"])
        nodo_c004 = rep.actual

        s = self._ejecutar_lineas(rep, ["DESHACER"])
        self.assertIn("Deshecho ORDENAR duracion (MERGE)", s)
        self.assertEqual(self._ids_lista(rep), ["C007", "C004", "C008"])
        self.assertIs(rep.actual, nodo_c004)
        self.assertEqual(rep.lista.indice(rep.actual), 1)

    def test_deshacer_general_ordenar_y_eliminar_combinados(self):
        rep = Reproductor(self.catalogo)
        self._ejecutar_lineas(
            rep,
            [
                "AGREGAR C007",
                "AGREGAR C004",
                "AGREGAR C008",
                "ORDENAR duracion MERGE",
                "IR_A C004",
                "ELIMINAR",
                "DESHACER",
                "IR_A C004",
                "DESHACER",
            ],
        )
        self.assertEqual(self._ids_lista(rep), ["C007", "C004", "C008"])
        self.assertTrue(rep._nodo_en_lista(rep.actual))
        self.assertEqual(rep.actual.dato.id, "C004")

    def test_deshacer_general_agregar_tras_eliminar_y_restaurar(self):
        rep = Reproductor(self.catalogo)
        salida = self._ejecutar_lineas(
            rep,
            [
                "AGREGAR C002",
                "AGREGAR C007",
                "SIGUIENTE",
                "ELIMINAR",
                "ELIMINAR",
                "DESHACER",
                "DESHACER",
                "DESHACER",
                "MOSTRAR",
            ],
        )
        self.assertNotIn("no pertenece", salida)
        self.assertIn("Deshecho AGREGAR: C007", salida)
        self.assertEqual(self._ids_lista(rep), ["C002"])
        self.assertTrue(rep._nodo_en_lista(rep.actual))
        self.assertEqual(rep.actual.dato.id, "C002")

    def test_repetir_on_y_off(self):
        # probamos que con repetir activo siguiente vuelve al primer nodo al llegar al final
        rep = Reproductor(self.catalogo)
        salida_on = self._ejecutar_lineas(
            rep,
            ["AGREGAR C002", "AGREGAR C007", "REPETIR on", "SIGUIENTE", "SIGUIENTE"],
        )
        self.assertIn("Modo repetir: on", salida_on)
        self.assertIs(rep.actual, rep.lista.primero)
        self.assertEqual(rep.actual.dato.id, "C002")

        # al apagarlo vuelve a quedarse en el final sin saltar al principio
        salida_off = self._ejecutar_lineas(
            rep,
            ["SIGUIENTE", "REPETIR off", "SIGUIENTE", "REPETIR invalido"],
        )
        self.assertIn("Modo repetir: off", salida_off)
        self.assertIn("Fin de la lista. Sigue sonando: C007", salida_off)
        self.assertIn("Error: uso REPETIR <on|off>", salida_off)
        self.assertIs(rep.actual, rep.lista.ultimo)


if __name__ == "__main__":
    unittest.main()
