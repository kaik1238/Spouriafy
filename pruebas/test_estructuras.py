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


from cancion import Cancion
from estructuras import Cola, Pila


class TestCancion(unittest.TestCase):
    def test_creacion_y_atributos(self):
        c = Cancion("C002", "Luz de marzo", "Los Faros", 212)
        self.assertEqual(c.id, "C002")
        self.assertEqual(c.titulo, "Luz de marzo")
        self.assertEqual(c.artista, "Los Faros")
        self.assertEqual(c.duracion, 212)

    def test_strip_en_campos_texto(self):
        c = Cancion("  C003 ", " Norte y sur  ", " Kilómetro Sur ", 227)
        self.assertEqual(c.id, "C003")
        self.assertEqual(c.titulo, "Norte y sur")
        self.assertEqual(c.artista, "Kilómetro Sur")

    def test_formato_menor_a_una_hora(self):
        c_cero = Cancion("C000", "Silencio", "Nadie", 0)
        self.assertEqual(str(c_cero), "C000 Silencio - Nadie (0:00)")

        c_un_digito = Cancion("C001", "Intro", "Los Faros", 5)
        self.assertEqual(str(c_un_digito), "C001 Intro - Los Faros (0:05)")

        c_normal = Cancion("C002", "Luz de marzo", "Los Faros", 212)
        self.assertEqual(str(c_normal), "C002 Luz de marzo - Los Faros (3:32)")

        c_min_exacto = Cancion("C003", "Exacto", "Los Faros", 60)
        self.assertEqual(str(c_min_exacto), "C003 Exacto - Los Faros (1:00)")

        c_limite = Cancion("C004", "Límite", "Marta Solé", 3599)
        self.assertEqual(str(c_limite), "C004 Límite - Marta Solé (59:59)")

    def test_formato_una_hora_o_mas(self):
        c_hora = Cancion("C010", "Directo", "Orquesta", 3600)
        self.assertEqual(str(c_hora), "C010 Directo - Orquesta (1:00:00)")

        c_larga = Cancion("C011", "Sinfonía", "Orquesta", 3725)
        self.assertEqual(str(c_larga), "C011 Sinfonía - Orquesta (1:02:05)")

    def test_campos_invalidos_value_error(self):
        with self.assertRaises(ValueError):
            Cancion("", "Título", "Artista", 120)
        with self.assertRaises(ValueError):
            Cancion("   ", "Título", "Artista", 120)
        with self.assertRaises(ValueError):
            Cancion(None, "Título", "Artista", 120)
        with self.assertRaises(ValueError):
            Cancion("C001", "", "Artista", 120)
        with self.assertRaises(ValueError):
            Cancion("C001", "   ", "Artista", 120)
        with self.assertRaises(ValueError):
            Cancion("C001", 123, "Artista", 120)
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "", 120)
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "  \t ", 120)
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", None, 120)

    def test_duracion_invalida_value_error(self):
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "Artista", -1)
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "Artista", True)
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "Artista", False)
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "Artista", 3.5)
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "Artista", "120")
        with self.assertRaises(ValueError):
            Cancion("C001", "Título", "Artista", None)


class TestPila(unittest.TestCase):
    def test_pila_vacia_inicial(self):
        p = Pila()
        self.assertTrue(p.es_vacia())
        with self.assertRaises(IndexError) as ctx_desapilar:
            p.desapilar()
        self.assertEqual(str(ctx_desapilar.exception), "Pila vacía")
        with self.assertRaises(IndexError) as ctx_cima:
            p.cima()
        self.assertEqual(str(ctx_cima.exception), "Pila vacía")

    def test_apilar_cima_desapilar_lifo(self):
        p = Pila()
        p.apilar("C001")
        self.assertFalse(p.es_vacia())
        self.assertEqual(p.cima(), "C001")

        p.apilar("C002")
        p.apilar("C003")
        # cima no debe eliminar el elemento
        self.assertEqual(p.cima(), "C003")
        self.assertEqual(p.cima(), "C003")

        self.assertEqual(p.desapilar(), "C003")
        self.assertEqual(p.cima(), "C002")
        self.assertEqual(p.desapilar(), "C002")
        self.assertEqual(p.desapilar(), "C001")
        self.assertTrue(p.es_vacia())

    def test_vaciar_y_reutilizar(self):
        p = Pila()
        p.apilar(10)
        self.assertEqual(p.desapilar(), 10)
        self.assertTrue(p.es_vacia())
        with self.assertRaises(IndexError):
            p.desapilar()

        p.apilar(20)
        p.apilar(30)
        self.assertFalse(p.es_vacia())
        self.assertEqual(p.desapilar(), 30)
        self.assertEqual(p.desapilar(), 20)
        self.assertTrue(p.es_vacia())


class TestCola(unittest.TestCase):
    def test_cola_vacia_inicial(self):
        c = Cola()
        self.assertTrue(c.es_vacia())
        self.assertEqual(len(c), 0)
        with self.assertRaises(IndexError) as ctx_desencolar:
            c.desencolar()
        self.assertEqual(str(ctx_desencolar.exception), "Cola vacía")
        with self.assertRaises(IndexError) as ctx_frente:
            c.frente()
        self.assertEqual(str(ctx_frente.exception), "Cola vacía")

    def test_encolar_en_vacia_y_desencolar_ultimo(self):
        c = Cola()
        c.encolar("C001")
        self.assertFalse(c.es_vacia())
        self.assertEqual(len(c), 1)
        self.assertIs(c._frente, c._final)
        self.assertEqual(c.frente(), "C001")

        self.assertEqual(c.desencolar(), "C001")
        self.assertTrue(c.es_vacia())
        self.assertEqual(len(c), 0)
        # Caso borde obligatorio: al desencolar el último, frente y final quedan en None
        self.assertIsNone(c._frente)
        self.assertIsNone(c._final)

    def test_fifo_frente_y_len(self):
        c = Cola()
        c.encolar("C001")
        c.encolar("C002")
        c.encolar("C003")
        self.assertEqual(len(c), 3)
        # frente no debe eliminar el elemento
        self.assertEqual(c.frente(), "C001")
        self.assertEqual(len(c), 3)

        self.assertEqual(c.desencolar(), "C001")
        self.assertEqual(len(c), 2)
        self.assertEqual(c.frente(), "C002")

        self.assertEqual(c.desencolar(), "C002")
        self.assertEqual(len(c), 1)
        self.assertEqual(c.desencolar(), "C003")
        self.assertEqual(len(c), 0)
        self.assertTrue(c.es_vacia())

    def test_encolar_tras_vaciar(self):
        c = Cola()
        c.encolar("A")
        self.assertEqual(c.desencolar(), "A")
        with self.assertRaises(IndexError):
            c.desencolar()

        c.encolar("B")
        c.encolar("C")
        self.assertEqual(len(c), 2)
        self.assertEqual(c.frente(), "B")
        self.assertEqual(c.desencolar(), "B")
        self.assertEqual(c.desencolar(), "C")
        self.assertTrue(c.es_vacia())
        self.assertEqual(len(c), 0)


from estructuras import HistorialLimitado


class TestHistorialLimitado(unittest.TestCase):
    def _verificar_enlaces(self, h, esperados):
        self.assertEqual(len(h), len(esperados))
        if len(esperados) == 0:
            self.assertTrue(h.es_vacia())
            self.assertIsNone(h._cima)
            self.assertIsNone(h._fondo)
            return

        self.assertFalse(h.es_vacia())
        self.assertIsNone(h._cima.ant)
        self.assertIsNone(h._fondo.sig)

        ida = []
        actual = h._cima
        while actual is not None:
            ida.append(actual.dato)
            actual = actual.sig
        self.assertEqual(ida, esperados)

        vuelta = []
        actual = h._fondo
        while actual is not None:
            vuelta.append(actual.dato)
            actual = actual.ant

        esperados_al_reves = []
        i = len(esperados) - 1
        while i >= 0:
            esperados_al_reves.append(esperados[i])
            i = i - 1
        self.assertEqual(vuelta, esperados_al_reves)

    def test_capacidad_invalida_value_error(self):
        with self.assertRaises(ValueError):
            HistorialLimitado(0)
        with self.assertRaises(ValueError):
            HistorialLimitado(-3)
        with self.assertRaises(ValueError):
            HistorialLimitado(True)
        with self.assertRaises(ValueError):
            HistorialLimitado(False)
        with self.assertRaises(ValueError):
            HistorialLimitado(2.5)
        with self.assertRaises(ValueError):
            HistorialLimitado("3")

    def test_historial_vacio_inicial(self):
        h = HistorialLimitado(3)
        self._verificar_enlaces(h, [])
        with self.assertRaises(IndexError):
            h.desapilar()
        with self.assertRaises(IndexError):
            h.cima()
        with self.assertRaises(IndexError):
            h.fondo()

    def test_capacidad_uno_descarta_anterior(self):
        h = HistorialLimitado(1)
        h.apilar("C001")
        self._verificar_enlaces(h, ["C001"])
        self.assertIs(h._cima, h._fondo)

        h.apilar("C002")
        self._verificar_enlaces(h, ["C002"])
        self.assertEqual(h.cima(), "C002")
        self.assertEqual(h.fondo(), "C002")
        self.assertIs(h._cima, h._fondo)

        self.assertEqual(h.desapilar(), "C002")
        self._verificar_enlaces(h, [])

    def test_descarte_mas_antiguo_al_superar_capacidad(self):
        h = HistorialLimitado(3)
        h.apilar("C001")
        h.apilar("C002")
        h.apilar("C003")
        self._verificar_enlaces(h, ["C003", "C002", "C001"])
        self.assertEqual(h.cima(), "C003")
        self.assertEqual(h.fondo(), "C001")

        h.apilar("C004")
        self._verificar_enlaces(h, ["C004", "C003", "C002"])
        self.assertEqual(h.cima(), "C004")
        self.assertEqual(h.fondo(), "C002")

        h.apilar("C005")
        self._verificar_enlaces(h, ["C005", "C004", "C003"])
        self.assertEqual(h.cima(), "C005")
        self.assertEqual(h.fondo(), "C003")

    def test_desapilar_y_reutilizar(self):
        h = HistorialLimitado(3)
        h.apilar("A")
        h.apilar("B")
        h.apilar("C")
        self.assertEqual(h.desapilar(), "C")
        self._verificar_enlaces(h, ["B", "A"])
        self.assertEqual(h.desapilar(), "B")
        self._verificar_enlaces(h, ["A"])
        self.assertEqual(h.desapilar(), "A")
        self._verificar_enlaces(h, [])

        h.apilar("X")
        h.apilar("Y")
        self._verificar_enlaces(h, ["Y", "X"])


if __name__ == "__main__":
    unittest.main()
