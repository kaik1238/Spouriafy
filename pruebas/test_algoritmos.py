import unittest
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


if __name__ == "__main__":
    unittest.main()
