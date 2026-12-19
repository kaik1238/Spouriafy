class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.ant = None
        self.sig = None

class ListaDoble:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0
    def es_vacia(self) -> bool: ...
    def __len__(self) -> int: ...
    def insertar_final(self, dato) -> Nodo: ...
    def insertar_despues(self, nodo: Nodo, dato) -> Nodo: ...
    def insertar_en(self, i: int, dato) -> Nodo: ...
    def eliminar(self, nodo: Nodo) -> None: ...
    def buscar(self, id: str) -> Nodo | None: ... # E1
    def indice(self, nodo: Nodo) -> int: ...
    def duracion_total_rec(self) -> int: # D1
        # Empezamos la suma recursiva desde el primer nodo de la lista
        return self._duracion_rec(self.primero)

    def _duracion_rec(self, nodo: Nodo) -> int:
        # Caso base: si llegamos al final (None), no hay mas duracion que sumar
        if nodo is None:
            return 0
        # Caso general: sumamos la duracion del nodo actual y seguimos con el siguiente
        return nodo.dato.duracion + self._duracion_rec(nodo.sig)

    def duracion_total_iter(self) -> int: # D1 (comparación)
        # Version iterativa recorriendo la lista con un puntero auxiliar
        total = 0
        actual = self.primero
        while actual is not None:
            total = total + actual.dato.duracion
            actual = actual.sig
        return total
    def canciones_de(self, artista: str) -> list[str]: # D2
        # Creamos la lista auxiliar permitida para ir guardando los id en orden
        resultado = []
        self._canciones_de_rec(self.primero, artista, resultado)
        return resultado

    def _canciones_de_rec(self, nodo: Nodo, artista: str, resultado: list[str]) -> None:
        # Caso base: si llegamos al final de la lista, paramos
        if nodo is None:
            return
        # Si la cancion es del artista buscado, metemos su id
        if nodo.dato.artista == artista:
            resultado.append(nodo.dato.id)
        # Caso general: seguimos mirando el siguiente nodo
        self._canciones_de_rec(nodo.sig, artista, resultado)
    def invertir(self) -> None: # D3
        # Si esta vacia o tiene 1 nodo, invertirla no cambia nada
        if self.n <= 1:
            return
        # Intercambiamos ant y sig en cada nodo recursivamente
        self._invertir_rec(self.primero)
        # Al final intercambiamos los extremos primero y ultimo
        aux = self.primero
        self.primero = self.ultimo
        self.ultimo = aux

    def _invertir_rec(self, nodo: Nodo) -> None:
        # Caso base: fin de la lista
        if nodo is None:
            return
        # Guardamos el siguiente original antes de cambiar los enlaces
        siguiente_original = nodo.sig
        nodo.sig = nodo.ant
        nodo.ant = siguiente_original
        # Caso general: avanzamos al siguiente nodo original
        self._invertir_rec(siguiente_original)

    def _mover_despues(self, nodo: Nodo, pos: Nodo) -> None:
        # 1. Desenganchamos el nodo de su posicion actual
        nodo.ant.sig = nodo.sig
        if nodo.sig is not None:
            nodo.sig.ant = nodo.ant
        else:
            self.ultimo = nodo.ant
        # 2. Si pos es None, pasa a ser el nuevo primero de la lista
        if pos is None:
            nodo.ant = None
            nodo.sig = self.primero
            self.primero.ant = nodo
            self.primero = nodo
        else:
            # Si no, lo metemos justo detras de pos (entre pos y pos.sig)
            nodo.ant = pos
            nodo.sig = pos.sig
            pos.sig.ant = nodo
            pos.sig = nodo

    def ordenar_insercion(self, clave) -> None: ... # F2
    def ordenar_merge(self, clave) -> None: ... # F3, D5

class Pila:
    def apilar(self, x) -> None: ...
    def desapilar(self): ... # IndexError si está vacía
    def cima(self): ...
    def es_vacia(self) -> bool: ...

class Cola:
    def encolar(self, x) -> None: ...
    def desencolar(self): ... # IndexError si está vacía
    def frente(self): ...
    def es_vacia(self) -> bool: ...
    def __len__(self) -> int: ...




