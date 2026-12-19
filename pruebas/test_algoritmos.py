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


if __name__ == "__main__":
    unittest.main()
