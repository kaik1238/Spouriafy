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
        c1 = CancionAux("C01", "Tema 1", "Artista A", 210)
        lista = crear_lista([c1])
        self.assertEqual(lista.duracion_total_rec(), 210)
        self.assertEqual(lista.duracion_total_iter(), 210)

    def test_varias_canciones_rec_igual_iter(self):
        canciones = [
            CancionAux("C01", "Tema 1", "Artista A", 180),
            CancionAux("C02", "Tema 2", "Artista B", 245),
            CancionAux("C03", "Tema 3", "Artista A", 95),
        ]
        lista = crear_lista(canciones)
        self.assertEqual(lista.duracion_total_rec(), 520)
        self.assertEqual(lista.duracion_total_iter(), 520)
        self.assertEqual(lista.duracion_total_rec(), lista.duracion_total_iter())


class TestCancionesDe(unittest.TestCase):
    def test_lista_vacia(self):
        lista = ListaDoble()
        self.assertEqual(lista.canciones_de("Artista A"), [])

    def test_artista_sin_canciones(self):
        canciones = [
            CancionAux("C01", "Tema 1", "Artista A", 180),
            CancionAux("C02", "Tema 2", "Artista B", 245),
        ]
        lista = crear_lista(canciones)
        self.assertEqual(lista.canciones_de("Artista Z"), [])

    def test_artista_varias_canciones_en_orden(self):
        canciones = [
            CancionAux("C01", "Tema 1", "Artista A", 180),
            CancionAux("C02", "Tema 2", "Artista B", 245),
            CancionAux("C03", "Tema 3", "Artista A", 95),
            CancionAux("C04", "Tema 4", "Artista A", 210),
        ]
        lista = crear_lista(canciones)
        self.assertEqual(lista.canciones_de("Artista A"), ["C01", "C03", "C04"])


class TestInvertir(unittest.TestCase):
    def test_vacia_y_un_nodo(self):
        vacia = ListaDoble()
        vacia.invertir()
        self.assertIsNone(vacia.primero)
        # Lista de 1 nodo: primero y ultimo siguen siendo el mismo nodo
        uno = crear_lista([CancionAux("C01", "T1", "A1", 100)])
        nodo = uno.primero
        uno.invertir()
        self.assertTrue(uno.primero is nodo and uno.ultimo is nodo)

    def test_varios_y_enlaces(self):
        # Comprobamos enlaces ida/vuelta y que los objetos Nodo no cambian
        lista = crear_lista([CancionAux("C01", "T1", "A", 10), CancionAux("C02", "T2", "A", 20), CancionAux("C03", "T3", "A", 30)])
        n1, n2, n3 = lista.primero, lista.primero.sig, lista.ultimo
        lista.invertir()
        self.assertTrue(lista.primero is n3 and lista.ultimo is n1)
        self.assertEqual([n3.sig, n2.sig, n1.sig, n1.ant, n2.ant, n3.ant], [n2, n1, None, n2, n3, None])


class TestOrdenarInsercion(unittest.TestCase):
    def test_vacia_y_un_nodo(self):
        # Con 0 o 1 cancion no debe fallar ni cambiar nada
        vacia = ListaDoble()
        vacia.ordenar_insercion(lambda c: c.duracion)
        self.assertIsNone(vacia.primero)
        uno = crear_lista([CancionAux("C01", "T1", "A1", 100)])
        uno.ordenar_insercion(lambda c: c.duracion)
        self.assertEqual(uno.primero.dato.id, "C01")

    def test_ordenada_e_inversa(self):
        # Probamos una lista al reves por duracion y comprobamos extremos
        lista = crear_lista([CancionAux("C01", "T1", "A", 300), CancionAux("C02", "T2", "A", 200), CancionAux("C03", "T3", "A", 100)])
        lista.ordenar_insercion(lambda c: c.duracion)
        ids = [lista.primero.dato.id, lista.primero.sig.dato.id, lista.ultimo.dato.id]
        self.assertEqual(ids, ["C03", "C02", "C01"])
        self.assertTrue(lista.primero.ant is None and lista.ultimo.sig is None)


if __name__ == "__main__":
    unittest.main()
