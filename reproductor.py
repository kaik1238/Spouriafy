from algoritmos import busqueda_binaria_iter, busqueda_binaria_rec
from estructuras import Cola, ListaDoble, Pila


def _clave_titulo(cancion):
    """Extrae el título de una canción para ordenar."""
    return cancion.titulo


def _clave_artista(cancion):
    """Extrae el artista de una canción para ordenar."""
    return cancion.artista


def _clave_duracion(cancion):
    """Extrae la duración de una canción para ordenar."""
    return cancion.duracion


def _formatear_duracion(segundos: int) -> str:
    """Formatea una duración en segundos como m:ss o h:mm:ss."""
    horas = segundos // 3600
    if horas > 0:
        minutos = (segundos % 3600) // 60
        segs = segundos % 60
        return f"{horas}:{minutos:02d}:{segs:02d}"
    minutos = segundos // 60
    segs = segundos % 60
    return f"{minutos}:{segs:02d}"


class Reproductor:
    """Reproductor ListaSonora: gestiona el catálogo, la lista, el historial,
    la cola de peticiones y la pila de deshacer.
    """

    def __init__(self, catalogo: list):
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()

    def _buscar_en_catalogo(self, id_cancion: str, usar_recursiva: bool = False):
        """Busca una canción por id en el catálogo ordenado mediante búsqueda binaria."""
        if len(self.catalogo) == 0:
            return None
        if usar_recursiva:
            return busqueda_binaria_rec(
                self.catalogo, id_cancion, 0, len(self.catalogo) - 1
            )
        return busqueda_binaria_iter(self.catalogo, id_cancion)

    def _sonar(self, nodo) -> None:
        """Marca un nodo como actual, apila su canción en el historial e imprime Sonando."""
        self.actual = nodo
        self.historial.apilar(self.actual.dato)
        print(f"Sonando: {self.actual.dato}")

    def ejecutar(self, linea: str) -> None:
        """Interpreta y ejecuta una línea de comando del reproductor."""
        linea_limpia = linea.strip()
        if linea_limpia == "":
            return

        print(f"> {linea_limpia}")
        partes = linea_limpia.split(None, 1)
        comando = partes[0]
        arg = ""
        if len(partes) > 1:
            arg = partes[1].strip()

        if comando == "AGREGAR":
            self._cmd_agregar(arg)
        elif comando == "INSERTAR":
            self._cmd_insertar(arg)
        elif comando == "SIGUIENTE":
            self._cmd_siguiente()
        elif comando == "ANTERIOR":
            self._cmd_anterior()
        elif comando == "ELIMINAR":
            self._cmd_eliminar()
        elif comando == "DESHACER":
            self._cmd_deshacer()
        elif comando == "IR_A":
            self._cmd_ir_a(arg)
        elif comando == "PEDIR":
            self._cmd_pedir(arg)
        elif comando == "PROCESAR":
            self._cmd_procesar()
        elif comando == "BUSCAR_ARTISTA":
            self._cmd_buscar_artista(arg)
        elif comando == "DURACION":
            self._cmd_duracion()
        elif comando == "ORDENAR":
            self._cmd_ordenar(arg)
        elif comando == "INVERTIR":
            self._cmd_invertir()
        elif comando == "HISTORIAL":
            self._cmd_historial(arg)
        elif comando == "MOSTRAR":
            self._cmd_mostrar()
        else:
            print(f"Comando desconocido: {comando}")

    def _cmd_agregar(self, id_cancion: str) -> None:
        if id_cancion == "":
            print("Error: falta el id")
            return
        cancion = self._buscar_en_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return

        estaba_vacia = self.lista.es_vacia()
        nodo = self.lista.insertar_final(cancion)
        # Regla 1: la primera canción pasa a ser actual sin apilarse en el historial
        if estaba_vacia:
            self.actual = nodo
        print(f"Añadida: {cancion}")

    def _cmd_insertar(self, id_cancion: str) -> None:
        if id_cancion == "":
            print("Error: falta el id")
            return
        cancion = self._buscar_en_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return

        estaba_vacia = self.lista.es_vacia()
        if estaba_vacia:
            nodo = self.lista.insertar_despues(None, cancion)
            self.actual = nodo
        else:
            self.lista.insertar_despues(self.actual, cancion)
        print(f"Insertada tras la actual: {cancion}")

    def _cmd_siguiente(self) -> None:
        if self.lista.es_vacia() or self.actual is None:
            print("Lista vacía")
            return
        if self.actual.sig is not None:
            self._sonar(self.actual.sig)
        else:
            print(f"Fin de la lista. Sigue sonando: {self.actual.dato}")

    def _cmd_anterior(self) -> None:
        if self.lista.es_vacia() or self.actual is None:
            print("Lista vacía")
            return
        if self.actual.ant is not None:
            self._sonar(self.actual.ant)
        else:
            print(f"Inicio de la lista. Sigue sonando: {self.actual.dato}")

    def _cmd_eliminar(self) -> None:
        if self.lista.es_vacia() or self.actual is None:
            print("Lista vacía")
            return

        cancion_eliminada = self.actual.dato
        pos = self.lista.indice(self.actual)
        nueva_actual = self.actual.sig
        if nueva_actual is None:
            nueva_actual = self.actual.ant

        self.deshacer.apilar((cancion_eliminada, pos))
        self.lista.eliminar(self.actual)
        self.actual = nueva_actual

        print(f"Eliminada: {cancion_eliminada}")
        if self.actual is not None:
            self._sonar(self.actual)
        else:
            print("Lista vacía")

    def _cmd_deshacer(self) -> None:
        if self.deshacer.es_vacia():
            print("Nada que deshacer")
            return

        cancion, pos = self.deshacer.desapilar()
        estaba_vacia = self.lista.es_vacia()
        longitud = len(self.lista)
        if pos < 0:
            pos = 0
        elif pos > longitud:
            pos = longitud

        nodo = self.lista.insertar_en(pos, cancion)
        if estaba_vacia:
            self.actual = nodo
        print(f"Restaurada: {cancion} en posición {pos + 1}")

    def _cmd_ir_a(self, id_cancion: str) -> None:
        if id_cancion == "":
            print("Error: falta el id")
            return
        nodo = self.lista.buscar(id_cancion)
        if nodo is None:
            print(f"{id_cancion} no está en la lista")
            return
        self._sonar(nodo)

    def _cmd_pedir(self, id_cancion: str) -> None:
        if id_cancion == "":
            print("Error: falta el id")
            return
        cancion = self._buscar_en_catalogo(id_cancion, usar_recursiva=True)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        self.peticiones.encolar(cancion)
        print(f"Petición registrada: {id_cancion} (en cola: {len(self.peticiones)})")

    def _cmd_procesar(self) -> None:
        contador = 0
        while not self.peticiones.es_vacia():
            cancion = self.peticiones.desencolar()
            estaba_vacia = self.lista.es_vacia()
            nodo = self.lista.insertar_final(cancion)
            if estaba_vacia:
                self.actual = nodo
            contador += 1
        print(f"Procesadas {contador} peticiones")

    def _cmd_buscar_artista(self, artista: str) -> None:
        if artista == "":
            print("Error: falta el artista")
            return
        ids = self.lista.canciones_de(artista)
        if len(ids) == 0:
            print(f"Ninguna canción de {artista}")
        else:
            print(f"Canciones de {artista}: {', '.join(ids)}")

    def _cmd_duracion(self) -> None:
        total = self.lista.duracion_total_rec()
        cantidad = len(self.lista)
        print(f"Duración total: {_formatear_duracion(total)} ({cantidad} canciones)")

    def _cmd_ordenar(self, arg: str) -> None:
        partes = arg.split()
        if len(partes) != 2:
            print("Error: uso ORDENAR <titulo|artista|duracion> <INSERCION|MERGE>")
            return

        campo = partes[0]
        algoritmo = partes[1]

        if campo == "titulo":
            clave = _clave_titulo
        elif campo == "artista":
            clave = _clave_artista
        elif campo == "duracion":
            clave = _clave_duracion
        else:
            print(f"Error: campo desconocido: {campo}")
            return

        if algoritmo == "INSERCION":
            self.lista.ordenar_insercion(clave)
        elif algoritmo == "MERGE":
            self.lista.ordenar_merge(clave)
        else:
            print(f"Error: algoritmo desconocido: {algoritmo}")
            return

        print(f"Lista ordenada por {campo} ({algoritmo})")

    def _cmd_invertir(self) -> None:
        self.lista.invertir()
        print("Lista invertida")

    def _cmd_historial(self, arg: str) -> None:
        if arg == "":
            print("Error: falta el número de canciones")
            return
        try:
            n = int(arg)
        except ValueError:
            print(f"Error: valor inválido para HISTORIAL: {arg}")
            return

        if n < 0:
            print("Error: HISTORIAL requiere un número no negativo")
            return

        aux = Pila()
        ids = []
        contador = 0
        while not self.historial.es_vacia() and contador < n:
            cancion = self.historial.desapilar()
            aux.apilar(cancion)
            ids.append(cancion.id)
            contador += 1

        # Restauramos la pila original sin modificar el orden de sus elementos
        while not aux.es_vacia():
            self.historial.apilar(aux.desapilar())

        if len(ids) == 0:
            print("Historial (últimas 0):")
        else:
            print(f"Historial (últimas {len(ids)}): {', '.join(ids)}")

    def _cmd_mostrar(self) -> None:
        if self.lista.es_vacia():
            print("(lista vacía)")
            return

        print(f"Lista ({len(self.lista)} canciones):")
        nodo = self.lista.primero
        pos = 1
        while nodo is not None:
            if nodo is self.actual:
                prefijo = "* "
            else:
                prefijo = "  "
            print(f"{prefijo}{pos}. {nodo.dato}")
            nodo = nodo.sig
            pos += 1
