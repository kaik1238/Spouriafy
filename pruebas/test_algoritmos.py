import os
import sys
import unittest

# Añadimos la carpeta principal para poder ejecutar este archivo directamente
ruta_raiz = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ruta_raiz not in sys.path:
    sys.path.insert(0, ruta_raiz)

from algoritmos import (
    busqueda_binaria_iter,
    busqueda_binaria_rec,
    busqueda_secuencial,
    ordenar_insercion_array,
    quicksort_array,
)
from estructuras import Nodo, ListaDoble


class CancionAux:
    # Clase sencilla para probar sin depender de si cancion.py esta terminado
    def __init__(self, id: str, titulo: str, artista: str, duracion: int):
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion


def crear_lista(elementos):
    # Enlaza nodos a mano para no depender de insertar_final (que lo hace otro companero)
    lista = ListaDoble()
    for elem in elementos:
        nuevo = Nodo(elem)
        if lista.primero is None:
            lista.primero = nuevo
            lista.ultimo = nuevo
        else:
            nuevo.ant = lista.ultimo
            lista.ultimo.sig = nuevo
            lista.ultimo = nuevo
        lista.n = lista.n + 1
    return lista


class TestDuracionTotal(unittest.TestCase):
    def test_lista_vacia(self):
        lista = ListaDoble()
        self.assertEqual(lista.duracion_total_rec(), 0)
        self.assertEqual(lista.duracion_total_iter(), 0)

    def test_una_cancion(self):
        c1 = CancionAux("C01", "Smells Like Teen Spirit", "Nirvana", 210)
        lista = crear_lista([c1])
        self.assertEqual(lista.duracion_total_rec(), 210)
        self.assertEqual(lista.duracion_total_iter(), 210)

    def test_varias_canciones_rec_igual_iter(self):
        canciones = [
            CancionAux("C01", "Come As You Are", "Nirvana", 180),
            CancionAux("C02", "Wonderwall", "Oasis", 245),
            CancionAux("C03", "Lithium", "Nirvana", 95),
        ]
        lista = crear_lista(canciones)
        self.assertEqual(lista.duracion_total_rec(), 520)
        self.assertEqual(lista.duracion_total_iter(), 520)
        self.assertEqual(lista.duracion_total_rec(), lista.duracion_total_iter())


class TestCancionesDe(unittest.TestCase):
    def test_lista_vacia(self):
        lista = ListaDoble()
        self.assertEqual(lista.canciones_de("Nirvana"), [])

    def test_artista_sin_canciones(self):
        canciones = [
            CancionAux("C01", "Come As You Are", "Nirvana", 180),
            CancionAux("C02", "Wonderwall", "Oasis", 245),
        ]
        lista = crear_lista(canciones)
        self.assertEqual(lista.canciones_de("Radiohead"), [])

    def test_artista_varias_canciones_en_orden(self):
        canciones = [
            CancionAux("C01", "Come As You Are", "Nirvana", 180),
            CancionAux("C02", "Wonderwall", "Oasis", 245),
            CancionAux("C03", "Lithium", "Nirvana", 95),
            CancionAux("C04", "In Bloom", "Nirvana", 210),
        ]
        lista = crear_lista(canciones)
        self.assertEqual(lista.canciones_de("Nirvana"), ["C01", "C03", "C04"])


class TestInvertir(unittest.TestCase):
    def test_vacia_y_un_nodo(self):
        vacia = ListaDoble()
        vacia.invertir()
        self.assertIsNone(vacia.primero)
        # Lista de 1 nodo: primero y ultimo siguen siendo el mismo nodo
        uno = crear_lista([CancionAux("C01", "Creep", "Radiohead", 100)])
        nodo = uno.primero
        uno.invertir()
        self.assertTrue(uno.primero is nodo and uno.ultimo is nodo)

    def test_varios_y_enlaces(self):
        # Comprobamos enlaces ida/vuelta y que los objetos Nodo no cambian
        lista = crear_lista([CancionAux("C01", "Creep", "Radiohead", 10), CancionAux("C02", "Song 2", "Blur", 20), CancionAux("C03", "Zombie", "The Cranberries", 30)])
        n1, n2, n3 = lista.primero, lista.primero.sig, lista.ultimo
        lista.invertir()
        self.assertTrue(lista.primero is n3 and lista.ultimo is n1)
        self.assertEqual([n3.sig, n2.sig, n1.sig, n1.ant, n2.ant, n3.ant], [n2, n1, None, n2, n3, None])


class TestOrdenarInsercion(unittest.TestCase):
    def test_vacia_y_un_nodo(self):
        vacia = ListaDoble()  # lista sin elementos
        vacia.ordenar_insercion(lambda c: c.duracion)  # no debe dar error
        self.assertIsNone(vacia.primero)  # sigue vacia
        uno = crear_lista([CancionAux("C01", "Creep", "Radiohead", 100)])  # lista de 1 nodo
        uno.ordenar_insercion(lambda c: c.duracion)
        self.assertEqual(uno.primero.dato.id, "C01")  # queda igual

    def test_ordenada_e_inversa(self):
        # Metemos 3 canciones ordenadas al reves por duracion
        lista = crear_lista([CancionAux("C01", "Alive", "Pearl Jam", 300), CancionAux("C02", "Bitter Sweet Symphony", "The Verve", 200), CancionAux("C03", "Song 2", "Blur", 100)])
        lista.ordenar_insercion(lambda c: c.duracion)  # ordenamos por duracion
        ids = [lista.primero.dato.id, lista.primero.sig.dato.id, lista.ultimo.dato.id]
        self.assertEqual(ids, ["C03", "C02", "C01"])  # debe quedar de menor a mayor
        self.assertTrue(lista.primero.ant is None and lista.ultimo.sig is None)  # extremos cerrados

    def test_estabilidad_y_mismos_nodos(self):
        # Ordenar por duracion y luego por artista debe mantener el orden por duracion en cada artista
        lista = crear_lista([CancionAux("C1", "Wonderwall", "Oasis", 200), CancionAux("C2", "Smells Like Teen Spirit", "Nirvana", 300), CancionAux("C3", "Lithium", "Nirvana", 100)])
        nodo_c1 = lista.primero  # guardamos referencia al nodo original de C1
        lista.ordenar_insercion(lambda c: c.duracion)  # primero por duracion
        lista.ordenar_insercion(lambda c: c.artista)  # luego por artista (estable)
        self.assertEqual([lista.primero.dato.id, lista.primero.sig.dato.id, lista.ultimo.dato.id], ["C3", "C2", "C1"])
        self.assertIs(lista.ultimo, nodo_c1)  # C1 debe seguir siendo el mismo objeto Nodo


class TestOrdenarMerge(unittest.TestCase):
    def test_vacia_y_un_nodo(self):
        vacia = ListaDoble()  # lista sin elementos
        vacia.ordenar_merge(lambda c: c.duracion)  # no debe fallar
        self.assertIsNone(vacia.primero)  # sigue vacia
        uno = crear_lista([CancionAux("C01", "Black Hole Sun", "Soundgarden", 318)])
        uno.ordenar_merge(lambda c: c.duracion)  # con 1 nodo queda igual
        self.assertEqual(uno.primero.dato.id, "C01")

    def test_inversa_y_enlaces(self):
        # Tres canciones de los 90 ordenadas de mayor a menor duracion
        lista = crear_lista([CancionAux("C01", "Paranoid Android", "Radiohead", 386), CancionAux("C02", "Losing My Religion", "R.E.M.", 268), CancionAux("C03", "Song 2", "Blur", 122)])
        lista.ordenar_merge(lambda c: c.duracion)  # ordenamos con mergesort
        self.assertEqual([lista.primero.dato.id, lista.primero.sig.dato.id, lista.ultimo.dato.id], ["C03", "C02", "C01"])
        self.assertEqual([lista.ultimo.ant.dato.id, lista.ultimo.ant.ant.dato.id], ["C02", "C03"])  # enlaces hacia atras bien puestos
        self.assertTrue(lista.primero.ant is None and lista.ultimo.sig is None)  # extremos cerrados con None

    def test_estabilidad_y_mismos_nodos(self):
        # Si ordenamos por duracion y luego por artista, cada artista mantiene el orden por duracion
        lista = crear_lista([
            CancionAux("C1", "Champagne Supernova", "Oasis", 447),
            CancionAux("C2", "Heart-Shaped Box", "Nirvana", 281),
            CancionAux("C3", "Lithium", "Nirvana", 257),
            CancionAux("C4", "Don't Look Back in Anger", "Oasis", 288),
        ])
        nodo_c1 = lista.primero  # guardamos la referencia original de C1
        lista.ordenar_merge(lambda c: c.duracion)  # primero por duracion
        lista.ordenar_merge(lambda c: c.artista)  # luego por artista (estable)
        orden = [lista.primero.dato.id, lista.primero.sig.dato.id, lista.ultimo.ant.dato.id, lista.ultimo.dato.id]
        self.assertEqual(orden, ["C3", "C2", "C4", "C1"])  # Nirvana (257, 281) y Oasis (288, 447)
        self.assertIs(lista.ultimo, nodo_c1)  # C1 sigue siendo el mismo objeto Nodo


class TestAleatorio(unittest.TestCase):
    def test_vacia_y_sin_perder_nodos(self):
        self.assertEqual(ListaDoble().orden_aleatorio(), [])  # si esta vacia devuelve []
        # Lista de 3 canciones de los 90 para comprobar que no se duplica ni pierde ninguna
        lista = crear_lista([CancionAux("C1", "Creep", "Radiohead", 238), CancionAux("C2", "Zombie", "The Cranberries", 306), CancionAux("C3", "Alive", "Pearl Jam", 341)])
        originales = [lista.primero, lista.primero.sig, lista.ultimo]
        barajados = lista.orden_aleatorio()  # sacamos los nodos barajados con Fisher-Yates
        self.assertEqual(len(barajados), 3)  # mismo numero de canciones
        for nodo in originales:
            self.assertTrue(any(nodo is x for x in barajados))  # cada Nodo original sigue ahi
        # Comprobamos que ListaDoble sigue en su orden original
        self.assertEqual([lista.primero.dato.id, lista.primero.sig.dato.id, lista.ultimo.dato.id], ["C1", "C2", "C3"])


# =============================================================================
# PRUEBAS DE ALGORITMOS DE CATALOGO (NICOLAS - PARTE B4 Y EXTRA)
# =============================================================================


def _extraer_ids(v: list) -> list:
    """Devuelve una lista con los ids de las canciones en el orden actual de v."""
    ids = []
    i = 0
    while i < len(v):
        ids.append(v[i].id)
        i = i + 1
    return ids


def _clave_id(c):
    return c.id


def _clave_titulo(c):
    return c.titulo


def _clave_artista(c):
    return c.artista


def _clave_duracion(c):
    return c.duracion


class TestOrdenarInsercionArray(unittest.TestCase):
    def test_vacia_y_un_elemento(self):
        vacia = []
        ordenar_insercion_array(vacia, _clave_id)
        self.assertEqual(vacia, [])

        c1 = CancionAux("C01", "Creep", "Radiohead", 238)
        uno = [c1]
        ordenar_insercion_array(uno, _clave_id)
        self.assertEqual(len(uno), 1)
        self.assertIs(uno[0], c1)

    def test_ya_ordenada_e_inversa_y_mezclada(self):
        ordenada = [
            CancionAux("C01", "A", "Artista 1", 100),
            CancionAux("C02", "B", "Artista 2", 200),
            CancionAux("C03", "C", "Artista 3", 300),
            CancionAux("C04", "D", "Artista 4", 400),
        ]
        ref_lista = ordenada
        ordenar_insercion_array(ordenada, _clave_id)
        self.assertIs(ordenada, ref_lista)
        self.assertEqual(_extraer_ids(ordenada), ["C01", "C02", "C03", "C04"])

        inversa = [
            CancionAux("C04", "D", "Artista 4", 400),
            CancionAux("C03", "C", "Artista 3", 300),
            CancionAux("C02", "B", "Artista 2", 200),
            CancionAux("C01", "A", "Artista 1", 100),
        ]
        ordenar_insercion_array(inversa, _clave_id)
        self.assertEqual(_extraer_ids(inversa), ["C01", "C02", "C03", "C04"])

        mezclada = [
            CancionAux("C03", "Song 2", "Blur", 122),
            CancionAux("C01", "Alive", "Pearl Jam", 341),
            CancionAux("C05", "Lithium", "Nirvana", 257),
            CancionAux("C02", "Creep", "Radiohead", 238),
            CancionAux("C04", "Zombie", "Cranberries", 306),
        ]
        ordenar_insercion_array(mezclada, _clave_duracion)
        self.assertEqual(_extraer_ids(mezclada), ["C03", "C02", "C05", "C04", "C01"])

    def test_estabilidad(self):
        c1 = CancionAux("C01", "Alpha", "Nirvana", 200)
        c2 = CancionAux("C02", "Beta", "Oasis", 150)
        c3 = CancionAux("C03", "Gamma", "Nirvana", 100)
        c4 = CancionAux("C04", "Delta", "Oasis", 150)
        c5 = CancionAux("C05", "Epsilon", "Nirvana", 200)
        catalogo = [c1, c2, c3, c4, c5]

        # Ordenar por duracion primero y luego por artista debe conservar el orden por duracion
        ordenar_insercion_array(catalogo, _clave_duracion)
        ordenar_insercion_array(catalogo, _clave_artista)
        self.assertEqual(_extraer_ids(catalogo), ["C03", "C01", "C05", "C02", "C04"])
        self.assertIs(catalogo[1], c1)
        self.assertIs(catalogo[2], c5)
        self.assertIs(catalogo[3], c2)
        self.assertIs(catalogo[4], c4)

    def test_claves_texto(self):
        catalogo = [
            CancionAux("C01", "Wonderwall", "Oasis", 258),
            CancionAux("C02", "Alive", "Pearl Jam", 341),
            CancionAux("C03", "Creep", "Radiohead", 238),
        ]
        ordenar_insercion_array(catalogo, _clave_titulo)
        self.assertEqual(_extraer_ids(catalogo), ["C02", "C03", "C01"])


class TestBusquedaSecuencial(unittest.TestCase):
    def test_vacia_y_un_elemento(self):
        self.assertIsNone(busqueda_secuencial([], "C01"))

        c1 = CancionAux("C01", "Creep", "Radiohead", 238)
        self.assertIs(busqueda_secuencial([c1], "C01"), c1)
        self.assertIsNone(busqueda_secuencial([c1], "C99"))

    def test_varios_extremos_centro_e_inexistente(self):
        c1 = CancionAux("C03", "Song 2", "Blur", 122)
        c2 = CancionAux("C01", "Alive", "Pearl Jam", 341)
        c3 = CancionAux("C05", "Lithium", "Nirvana", 257)
        c4 = CancionAux("C02", "Creep", "Radiohead", 238)
        c5 = CancionAux("C04", "Zombie", "Cranberries", 306)
        v = [c1, c2, c3, c4, c5]

        # Funciona aunque el array no este ordenado
        self.assertIs(busqueda_secuencial(v, "C03"), c1)
        self.assertIs(busqueda_secuencial(v, "C05"), c3)
        self.assertIs(busqueda_secuencial(v, "C04"), c5)
        self.assertIsNone(busqueda_secuencial(v, "C00"))
        self.assertIsNone(busqueda_secuencial(v, "C99"))

    def test_id_repetido_devuelve_primera(self):
        primera = CancionAux("C01", "Primera", "A", 100)
        segunda = CancionAux("C01", "Segunda", "B", 200)
        self.assertIs(busqueda_secuencial([primera, segunda], "C01"), primera)


class TestBusquedaBinariaIter(unittest.TestCase):
    def test_vacia_y_un_elemento(self):
        self.assertIsNone(busqueda_binaria_iter([], "C01"))

        c1 = CancionAux("C01", "Creep", "Radiohead", 238)
        self.assertIs(busqueda_binaria_iter([c1], "C01"), c1)
        self.assertIsNone(busqueda_binaria_iter([c1], "C00"))
        self.assertIsNone(busqueda_binaria_iter([c1], "C02"))

    def test_varios_extremos_centro_e_inexistente(self):
        v = [
            CancionAux("C01", "A", "Artista", 100),
            CancionAux("C03", "B", "Artista", 120),
            CancionAux("C05", "C", "Artista", 140),
            CancionAux("C07", "D", "Artista", 160),
            CancionAux("C09", "E", "Artista", 180),
        ]
        # Extremos y centro
        self.assertIs(busqueda_binaria_iter(v, "C01"), v[0])
        self.assertIs(busqueda_binaria_iter(v, "C05"), v[2])
        self.assertIs(busqueda_binaria_iter(v, "C09"), v[4])
        # Resto de elementos
        self.assertIs(busqueda_binaria_iter(v, "C03"), v[1])
        self.assertIs(busqueda_binaria_iter(v, "C07"), v[3])
        # Inexistentes: menor, intermedio y mayor
        self.assertIsNone(busqueda_binaria_iter(v, "C00"))
        self.assertIsNone(busqueda_binaria_iter(v, "C04"))
        self.assertIsNone(busqueda_binaria_iter(v, "C99"))

    def test_longitud_par(self):
        v = [
            CancionAux("C02", "A", "Artista", 100),
            CancionAux("C04", "B", "Artista", 120),
            CancionAux("C06", "C", "Artista", 140),
            CancionAux("C08", "D", "Artista", 160),
        ]
        self.assertIs(busqueda_binaria_iter(v, "C02"), v[0])
        self.assertIs(busqueda_binaria_iter(v, "C04"), v[1])
        self.assertIs(busqueda_binaria_iter(v, "C06"), v[2])
        self.assertIs(busqueda_binaria_iter(v, "C08"), v[3])
        self.assertIsNone(busqueda_binaria_iter(v, "C05"))


class TestBusquedaBinariaRec(unittest.TestCase):
    def test_vacia_y_un_elemento(self):
        self.assertIsNone(busqueda_binaria_rec([], "C01", 0, -1))

        c1 = CancionAux("C01", "Creep", "Radiohead", 238)
        self.assertIs(busqueda_binaria_rec([c1], "C01", 0, 0), c1)
        self.assertIsNone(busqueda_binaria_rec([c1], "C00", 0, 0))
        self.assertIsNone(busqueda_binaria_rec([c1], "C02", 0, 0))

    def test_varios_extremos_centro_e_inexistente(self):
        v = [
            CancionAux("C01", "A", "Artista", 100),
            CancionAux("C03", "B", "Artista", 120),
            CancionAux("C05", "C", "Artista", 140),
            CancionAux("C07", "D", "Artista", 160),
            CancionAux("C09", "E", "Artista", 180),
        ]
        fin = len(v) - 1
        self.assertIs(busqueda_binaria_rec(v, "C01", 0, fin), v[0])
        self.assertIs(busqueda_binaria_rec(v, "C05", 0, fin), v[2])
        self.assertIs(busqueda_binaria_rec(v, "C09", 0, fin), v[4])
        self.assertIs(busqueda_binaria_rec(v, "C03", 0, fin), v[1])
        self.assertIs(busqueda_binaria_rec(v, "C07", 0, fin), v[3])
        self.assertIsNone(busqueda_binaria_rec(v, "C00", 0, fin))
        self.assertIsNone(busqueda_binaria_rec(v, "C06", 0, fin))
        self.assertIsNone(busqueda_binaria_rec(v, "C99", 0, fin))

    def test_subrango(self):
        v = [
            CancionAux("C01", "A", "Artista", 100),
            CancionAux("C03", "B", "Artista", 120),
            CancionAux("C05", "C", "Artista", 140),
            CancionAux("C07", "D", "Artista", 160),
            CancionAux("C09", "E", "Artista", 180),
        ]
        self.assertIs(busqueda_binaria_rec(v, "C05", 1, 3), v[2])
        self.assertIsNone(busqueda_binaria_rec(v, "C01", 1, 3))
        self.assertIsNone(busqueda_binaria_rec(v, "C09", 1, 3))


class TestQuicksortArray(unittest.TestCase):
    def test_vacia_y_un_elemento(self):
        vacia = []
        quicksort_array(vacia, _clave_id)
        self.assertEqual(vacia, [])

        c1 = CancionAux("C01", "Creep", "Radiohead", 238)
        uno = [c1]
        quicksort_array(uno, _clave_id)
        self.assertEqual(len(uno), 1)
        self.assertIs(uno[0], c1)

    def test_ordenada_inversa_y_mezclada(self):
        ordenada = [
            CancionAux("C01", "A", "Artista", 100),
            CancionAux("C02", "B", "Artista", 200),
            CancionAux("C03", "C", "Artista", 300),
            CancionAux("C04", "D", "Artista", 400),
            CancionAux("C05", "E", "Artista", 500),
        ]
        quicksort_array(ordenada, _clave_id)
        self.assertEqual(_extraer_ids(ordenada), ["C01", "C02", "C03", "C04", "C05"])

        inversa = [
            CancionAux("C05", "E", "Artista", 500),
            CancionAux("C04", "D", "Artista", 400),
            CancionAux("C03", "C", "Artista", 300),
            CancionAux("C02", "B", "Artista", 200),
            CancionAux("C01", "A", "Artista", 100),
        ]
        quicksort_array(inversa, _clave_id)
        self.assertEqual(_extraer_ids(inversa), ["C01", "C02", "C03", "C04", "C05"])

        mezclada = [
            CancionAux("C04", "Zombie", "Cranberries", 306),
            CancionAux("C01", "Alive", "Pearl Jam", 341),
            CancionAux("C03", "Song 2", "Blur", 122),
            CancionAux("C05", "Lithium", "Nirvana", 257),
            CancionAux("C02", "Creep", "Radiohead", 238),
        ]
        quicksort_array(mezclada, _clave_duracion)
        self.assertEqual(_extraer_ids(mezclada), ["C03", "C02", "C05", "C04", "C01"])

    def test_duplicados_y_coherencia_con_insercion(self):
        v_qs = [
            CancionAux("C01", "A", "Artista", 200),
            CancionAux("C02", "B", "Artista", 200),
            CancionAux("C03", "C", "Artista", 100),
            CancionAux("C04", "D", "Artista", 200),
            CancionAux("C05", "E", "Artista", 100),
            CancionAux("C06", "F", "Artista", 300),
            CancionAux("C07", "G", "Artista", 100),
        ]
        v_ins = list(v_qs)
        quicksort_array(v_qs, _clave_duracion)
        ordenar_insercion_array(v_ins, _clave_duracion)
        i = 0
        while i < len(v_qs):
            self.assertEqual(v_qs[i].duracion, v_ins[i].duracion)
            i = i + 1

    def test_todos_iguales_y_dos_elementos(self):
        iguales = [
            CancionAux("C01", "A", "Artista", 150),
            CancionAux("C02", "B", "Artista", 150),
            CancionAux("C03", "C", "Artista", 150),
            CancionAux("C04", "D", "Artista", 150),
        ]
        quicksort_array(iguales, _clave_duracion)
        self.assertEqual(len(iguales), 4)
        i = 0
        while i < len(iguales):
            self.assertEqual(iguales[i].duracion, 150)
            i = i + 1

        dos = [
            CancionAux("C02", "B", "Artista", 200),
            CancionAux("C01", "A", "Artista", 100),
        ]
        quicksort_array(dos, _clave_id)
        self.assertEqual(_extraer_ids(dos), ["C01", "C02"])

    def test_claves_texto(self):
        v = [
            CancionAux("C01", "Wonderwall", "Oasis", 258),
            CancionAux("C02", "Alive", "Pearl Jam", 341),
            CancionAux("C03", "Creep", "Radiohead", 238),
        ]
        quicksort_array(v, _clave_titulo)
        self.assertEqual(_extraer_ids(v), ["C02", "C03", "C01"])


if __name__ == "__main__":
    unittest.main()
