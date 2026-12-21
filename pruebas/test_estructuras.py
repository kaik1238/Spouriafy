import os
import sys
import unittest

# anadimos la carpeta principal para poder importar estructuras sin fallo
ruta_raiz = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ruta_raiz not in sys.path:
    sys.path.insert(0, ruta_raiz)

from estructuras import ListaDoble, Nodo


# clase auxiliar sencilla para no depender todavia del archivo cancion
class CancionPrueba:
    def __init__(self, id, titulo):
        # guardamos solo identificador y titulo para las pruebas de busqueda
        self.id = id
        self.titulo = titulo


class TestNodo(unittest.TestCase):
    def test_crear_nodo_suelto(self):
        # al crear un nodo debe guardar el dato y tener sus enlaces vacios
        n = Nodo("C001")
        self.assertEqual(n.dato, "C001")
        self.assertIsNone(n.ant)
        self.assertIsNone(n.sig)


class TestListaDoble(unittest.TestCase):
    # funcion de ayuda para comprobar enlaces hacia delante y hacia atras
    def revisar_enlaces(self, lista, esperados):
        self.assertEqual(len(lista), len(esperados))

        # si no esperamos elementos miramos que todo este vacio
        if len(esperados) == 0:
            self.assertEqual(lista.es_vacia(), True)
            self.assertIsNone(lista.primero)
            self.assertIsNone(lista.ultimo)
            return

        # en una lista con datos los extremos deben apuntar a None hacia fuera
        self.assertFalse(lista.es_vacia())
        self.assertIsNone(lista.primero.ant)
        self.assertIsNone(lista.ultimo.sig)

        # recorremos de principio a fin siguiendo el puntero siguiente
        ida = []
        actual = lista.primero
        while actual is not None:
            ida.append(actual.dato)
            actual = actual.sig
        self.assertEqual(ida, esperados)

        # recorremos del final al principio siguiendo el puntero anterior
        vuelta = []
        actual = lista.ultimo
        while actual is not None:
            vuelta.append(actual.dato)
            actual = actual.ant

        # invertimos la lista esperada a mano para comparar la vuelta
        al_reves = []
        k = len(esperados) - 1
        while k >= 0:
            al_reves.append(esperados[k])
            k = k - 1
        self.assertEqual(vuelta, al_reves)

    def test_lista_recien_creada(self):
        # una lista nueva empieza sin nodos y con tamano cero
        lista = ListaDoble()
        self.revisar_enlaces(lista, [])

    def test_insertar_final_uno_y_varios(self):
        # probamos a meter primero una cancion y luego varias al final
        lista = ListaDoble()
        n1 = lista.insertar_final("C001")
        self.assertIs(lista.primero, n1)
        self.assertIs(lista.ultimo, n1)
        self.revisar_enlaces(lista, ["C001"])

        n2 = lista.insertar_final("C002")
        n3 = lista.insertar_final("C003")
        self.assertIs(lista.primero, n1)
        self.assertIs(lista.ultimo, n3)
        self.assertIs(n1.sig, n2)
        self.assertIs(n2.ant, n1)
        self.revisar_enlaces(lista, ["C001", "C002", "C003"])

    def test_insertar_despues_lista_vacia(self):
        # primer caso borde de insertar despues cuando no hay nada en la lista
        lista = ListaDoble()
        n1 = lista.insertar_despues(None, "C001")
        self.assertIs(lista.primero, n1)
        self.assertIs(lista.ultimo, n1)
        self.revisar_enlaces(lista, ["C001"])

    def test_insertar_despues_del_ultimo(self):
        # segundo caso borde insertar detras del nodo final y mover ultimo
        lista = ListaDoble()
        n1 = lista.insertar_final("C001")
        n2 = lista.insertar_despues(n1, "C002")
        self.assertIs(lista.ultimo, n2)
        self.assertIs(n1.sig, n2)
        self.assertIs(n2.ant, n1)
        self.revisar_enlaces(lista, ["C001", "C002"])

    def test_insertar_despues_en_medio(self):
        # tercer caso borde meter un nodo nuevo entre dos nodos que ya estaban
        lista = ListaDoble()
        n1 = lista.insertar_final("C001")
        n3 = lista.insertar_final("C003")
        n2 = lista.insertar_despues(n1, "C002")
        self.assertIs(n1.sig, n2)
        self.assertIs(n2.ant, n1)
        self.assertIs(n2.sig, n3)
        self.assertIs(n3.ant, n2)
        self.revisar_enlaces(lista, ["C001", "C002", "C003"])

    def test_insertar_despues_errores(self):
        # miramos que salte error si pasamos un nodo invalido o suelto
        lista = ListaDoble()
        suelto = Nodo("C999")
        with self.assertRaises(ValueError):
            lista.insertar_despues(suelto, "C001")

        lista.insertar_final("C001")
        lista.insertar_final("C002")
        with self.assertRaises(ValueError):
            lista.insertar_despues(None, "C003")
        with self.assertRaises(ValueError):
            lista.insertar_despues(suelto, "C003")

    def test_insertar_en_varias_posiciones(self):
        # probamos insertar por indice en vacia, al inicio, al final y en medio
        lista = ListaDoble()
        lista.insertar_en(0, "C002")
        lista.insertar_en(0, "C001")
        lista.insertar_en(2, "C004")
        lista.insertar_en(2, "C003")
        self.revisar_enlaces(lista, ["C001", "C002", "C003", "C004"])

    def test_insertar_en_fuera_de_rango(self):
        # indices negativos o mayores que la longitud deben dar error de indice
        lista = ListaDoble()
        lista.insertar_final("C001")
        with self.assertRaises(IndexError):
            lista.insertar_en(-1, "C002")
        with self.assertRaises(IndexError):
            lista.insertar_en(2, "C002")

    def test_eliminar_unico_elemento(self):
        # comprobamos que al borrar el unico nodo todo buelve a quedar vacio
        lista = ListaDoble()
        n1 = lista.insertar_final("C001")
        lista.eliminar(n1)
        self.revisar_enlaces(lista, [])
        self.assertIsNone(n1.ant)
        self.assertIsNone(n1.sig)

    def test_eliminar_primero(self):
        # segundo caso borde de eliminar quitando la cabeza de la lista
        lista = ListaDoble()
        n1 = lista.insertar_final("C001")
        n2 = lista.insertar_final("C002")
        lista.insertar_final("C003")
        lista.eliminar(n1)
        self.assertIs(lista.primero, n2)
        self.revisar_enlaces(lista, ["C002", "C003"])
        self.assertIsNone(n1.ant)
        self.assertIsNone(n1.sig)

    def test_eliminar_ultimo(self):
        # tercer caso borde de eliminar quitando el nodo del final
        lista = ListaDoble()
        lista.insertar_final("C001")
        n2 = lista.insertar_final("C002")
        n3 = lista.insertar_final("C003")
        lista.eliminar(n3)
        self.assertIs(lista.ultimo, n2)
        self.revisar_enlaces(lista, ["C001", "C002"])
        self.assertIsNone(n3.ant)
        self.assertIsNone(n3.sig)

    def test_eliminar_en_medio(self):
        # probamos ha borrar el nodo que esta justo en mitad de la lista
        lista = ListaDoble()
        n1 = lista.insertar_final("C001")
        n2 = lista.insertar_final("C002")
        n3 = lista.insertar_final("C003")
        lista.eliminar(n2)
        self.assertIs(n1.sig, n3)
        self.assertIs(n3.ant, n1)
        self.revisar_enlaces(lista, ["C001", "C003"])
        self.assertIsNone(n2.ant)
        self.assertIsNone(n2.sig)

    def test_eliminar_errores(self):
        # borrar sobre lista vacia o pasar None tiene que lanzar excepcion
        lista = ListaDoble()
        suelto = Nodo("C001")
        with self.assertRaises(IndexError):
            lista.eliminar(suelto)

        lista.insertar_final("C001")
        lista.insertar_final("C002")
        with self.assertRaises(ValueError):
            lista.eliminar(None)
        with self.assertRaises(ValueError):
            lista.eliminar(suelto)

    def test_buscar_existente_ausente_y_repetida(self):
        # probamos busqueda secuencial en vacia, con repetidas y con ausente
        lista = ListaDoble()
        self.assertIsNone(lista.buscar("C001"))

        c1 = CancionPrueba("C001", "Primera")
        c2 = CancionPrueba("C002", "Segunda")
        c1_copia = CancionPrueba("C001", "Repetida")

        n1 = lista.insertar_final(c1)
        n2 = lista.insertar_final(c2)
        lista.insertar_final(c1_copia)

        # cuando el identificador esta dos veces tiene que devolver el primero
        self.assertIs(lista.buscar("C001"), n1)
        self.assertIs(lista.buscar("C002"), n2)
        self.assertIsNone(lista.buscar("C999"))

    def test_indice_y_nodo_ajeno(self):
        # comprobamos que indice distingue nodos distintos aunque tengan igual dato
        lista = ListaDoble()
        n0 = lista.insertar_final("C001")
        n1 = lista.insertar_final("C002")
        n2 = lista.insertar_final("C001")

        self.assertEqual(lista.indice(n0), 0)
        self.assertEqual(lista.indice(n1), 1)
        self.assertEqual(lista.indice(n2), 2)

        ajeno = Nodo("C001")
        with self.assertRaises(ValueError):
            lista.indice(ajeno)
        with self.assertRaises(ValueError):
            lista.indice(None)


if __name__ == "__main__":
    unittest.main()
