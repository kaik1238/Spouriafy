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


if __name__ == "__main__":
    unittest.main()
