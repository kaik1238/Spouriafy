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

    def __init__(self, catalogo: list, deshacer_general: bool = True):
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()
        self.deshacer_general = deshacer_general
        # bandera para controlar si al llegar al final volvemos a la primera
        self.repetir = False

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
        elif comando == "REPETIR":
            self._cmd_repetir(arg)
        else:
            print(f"Comando desconocido: {comando}")

    def _copiar_orden_nodos(self) -> Cola:
        """Guarda las referencias a los nodos de la lista en su orden actual."""
        orden = Cola()
        nodo = self.lista.primero
        while nodo is not None:
            orden.encolar(nodo)
            nodo = nodo.sig
        return orden

    def _restaurar_orden_nodos(self, orden_previo: Cola) -> None:
        """Reenlaza los nodos existentes siguiendo el orden guardado en orden_previo."""
        if orden_previo.es_vacia():
            return
        primero = orden_previo.desencolar()
        primero.ant = None
        anterior = primero
        while not orden_previo.es_vacia():
            actual = orden_previo.desencolar()
            anterior.sig = actual
            actual.ant = anterior
            anterior = actual
        anterior.sig = None
        self.lista.primero = primero
        self.lista.ultimo = anterior

    def _nodo_en_lista(self, objetivo) -> bool:
        """Comprueba si una referencia de nodo sigue dentro de la lista."""
        actual = self.lista.primero
        while actual is not None:
            if actual is objetivo:
                return True
            actual = actual.sig
        return False

    def _reinsertar_nodo_en(self, pos: int, nodo) -> None:
        """Reinserta un nodo existente (ya desligado) en la posición pos de la lista."""
        nodo.ant = None
        nodo.sig = None
        if self.lista.es_vacia():
            self.lista.primero = nodo
            self.lista.ultimo = nodo
        elif pos <= 0:
            nodo.sig = self.lista.primero
            self.lista.primero.ant = nodo
            self.lista.primero = nodo
        elif pos >= len(self.lista):
            nodo.ant = self.lista.ultimo
            self.lista.ultimo.sig = nodo
            self.lista.ultimo = nodo
        else:
            actual = self.lista.primero
            i = 0
            while i < pos - 1:
                actual = actual.sig
                i = i + 1
            siguiente = actual.sig
            nodo.ant = actual
            nodo.sig = siguiente
            actual.sig = nodo
            siguiente.ant = nodo
        self.lista.n = self.lista.n + 1

    def _cmd_agregar(self, id_cancion: str) -> None:
        if id_cancion == "":
            print("Error: falta el id")
            return
        cancion = self._buscar_en_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return

        estaba_vacia = self.lista.es_vacia()
        actual_anterior = self.actual
        nodo = self.lista.insertar_final(cancion)
        # Regla 1: la primera canción pasa a ser actual sin apilarse en el historial
        if estaba_vacia:
            self.actual = nodo
        if self.deshacer_general:
            self.deshacer.apilar(("AGREGAR", nodo, actual_anterior))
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
        actual_anterior = self.actual
        if estaba_vacia:
            nodo = self.lista.insertar_despues(None, cancion)
            self.actual = nodo
        else:
            nodo = self.lista.insertar_despues(self.actual, cancion)
        if self.deshacer_general:
            self.deshacer.apilar(("INSERTAR", nodo, actual_anterior))
        print(f"Insertada tras la actual: {cancion}")

    def _cmd_siguiente(self) -> None:
        if self.lista.es_vacia() or self.actual is None:
            print("Lista vacía")
            return
        if self.actual.sig is not None:
            self._sonar(self.actual.sig)
        elif self.repetir:
            # con repetir activado saltamos al primer nodo sin hacer circular la lista
            self._sonar(self.lista.primero)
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

        nodo_eliminado = self.actual
        cancion_eliminada = nodo_eliminado.dato
        pos = self.lista.indice(nodo_eliminado)
        nueva_actual = nodo_eliminado.sig
        if nueva_actual is None:
            nueva_actual = nodo_eliminado.ant

        self.deshacer.apilar(("ELIMINAR", cancion_eliminada, pos, nodo_eliminado))
        self.lista.eliminar(nodo_eliminado)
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

        accion = self.deshacer.desapilar()
        tipo = accion[0]

        if tipo == "ELIMINAR":
            cancion = accion[1]
            pos = accion[2]
            estaba_vacia = self.lista.es_vacia()
            longitud = len(self.lista)
            if pos < 0:
                pos = 0
            elif pos > longitud:
                pos = longitud

            # Reinsertamos el mismo objeto Nodo para mantener válidas las referencias
            # guardadas en otras acciones de deshacer (AGREGAR, INSERTAR, ORDENAR).
            if len(accion) >= 4 and accion[3] is not None:
                nodo = accion[3]
                self._reinsertar_nodo_en(pos, nodo)
            else:
                nodo = self.lista.insertar_en(pos, cancion)
            if estaba_vacia:
                self.actual = nodo
            print(f"Restaurada: {cancion} en posición {pos + 1}")
        elif tipo == "AGREGAR" or tipo == "INSERTAR":
            nodo = accion[1]
            actual_anterior = accion[2]
            cancion = nodo.dato
            if not self._nodo_en_lista(nodo):
                nodo = self.lista.buscar(cancion.id)
            if nodo is not None:
                self.lista.eliminar(nodo)
            if actual_anterior is not None and not self._nodo_en_lista(actual_anterior):
                actual_anterior = self.lista.buscar(actual_anterior.dato.id)
            self.actual = actual_anterior
            print(f"Deshecho {tipo}: {cancion}")
        elif tipo == "PROCESAR":
            cantidad = accion[1]
            actual_anterior = accion[2]
            # Retiramos los últimos 'cantidad' nodos guardando sus canciones en una pila
            # para devolverlas a la cola de peticiones en su orden original (FIFO).
            pila_recuperadas = Pila()
            for _ in range(cantidad):
                ultimo_nodo = self.lista.ultimo
                pila_recuperadas.apilar(ultimo_nodo.dato)
                self.lista.eliminar(ultimo_nodo)
            self.actual = actual_anterior

            cola_posteriores = Cola()
            while not self.peticiones.es_vacia():
                cola_posteriores.encolar(self.peticiones.desencolar())
            while not pila_recuperadas.es_vacia():
                self.peticiones.encolar(pila_recuperadas.desapilar())
            while not cola_posteriores.es_vacia():
                self.peticiones.encolar(cola_posteriores.desencolar())
            print(f"Deshecho PROCESAR: {cantidad} peticiones devueltas a la cola")
        elif tipo == "INVERTIR":
            self.lista.invertir()
            print("Deshecho INVERTIR: orden anterior restaurado")
        elif tipo == "ORDENAR":
            campo = accion[1]
            algoritmo = accion[2]
            orden_previo = accion[3]
            self._restaurar_orden_nodos(orden_previo)
            if self.actual is not None and not self._nodo_en_lista(self.actual):
                self.actual = self.lista.buscar(self.actual.dato.id)
            print(f"Deshecho ORDENAR {campo} ({algoritmo}): orden anterior restaurado")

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
        actual_anterior = self.actual
        while not self.peticiones.es_vacia():
            cancion = self.peticiones.desencolar()
            estaba_vacia = self.lista.es_vacia()
            nodo = self.lista.insertar_final(cancion)
            if estaba_vacia:
                self.actual = nodo
            contador += 1
        if self.deshacer_general and contador > 0:
            self.deshacer.apilar(("PROCESAR", contador, actual_anterior))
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

        if algoritmo != "INSERCION" and algoritmo != "MERGE":
            print(f"Error: algoritmo desconocido: {algoritmo}")
            return

        orden_previo = None
        if self.deshacer_general and len(self.lista) >= 2:
            orden_previo = self._copiar_orden_nodos()

        if algoritmo == "INSERCION":
            self.lista.ordenar_insercion(clave)
        else:
            self.lista.ordenar_merge(clave)

        if orden_previo is not None:
            self.deshacer.apilar(("ORDENAR", campo, algoritmo, orden_previo))

        print(f"Lista ordenada por {campo} ({algoritmo})")

    def _cmd_invertir(self) -> None:
        if self.deshacer_general and len(self.lista) >= 2:
            self.deshacer.apilar(("INVERTIR",))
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

    def _cmd_repetir(self, arg: str) -> None:
        # activamos o desactivamos la vuelta al inicio al pulsar siguiente en la ultima
        modo = arg.lower()
        if modo == "on":
            self.repetir = True
            print("Modo repetir: on")
        elif modo == "off":
            self.repetir = False
            print("Modo repetir: off")
        else:
            print("Error: uso REPETIR <on|off>")
