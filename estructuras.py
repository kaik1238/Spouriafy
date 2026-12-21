# clase que representa cada nodo de la lista doblemente enlazada
class Nodo:
    def __init__(self, dato):
        # guardamos el dato que suele ser una cancion
        self.dato = dato
        # enlaces al nodo anterior y al siguiente inicialmente vacios
        self.ant = None
        self.sig = None


# lista doblemente enlazada propia sin nodos centinela ni circular
class ListaDoble:
    def __init__(self):
        # referencias al principio y al final de la lista
        self.primero = None
        self.ultimo = None
        # contador para saber cuantas canciones hay sin recorrer la lista
        self.n = 0

    def es_vacia(self) -> bool:
        # miramos el contador para saber al instante si no hay elementos
        return self.n == 0

    def __len__(self) -> int:
        # devolvemos el numero de nodos guardados actualmente
        return self.n

    def insertar_final(self, dato) -> Nodo: ...
    def insertar_despues(self, nodo: Nodo, dato) -> Nodo: ...
    def insertar_en(self, i: int, dato) -> Nodo: ...
    def eliminar(self, nodo: Nodo) -> None: ...
    def buscar(self, id: str) -> Nodo | None: ... # E1
    def indice(self, nodo: Nodo) -> int: ...
    def duracion_total_rec(self) -> int: ... # D1
    def duracion_total_iter(self) -> int: ... # D1 (comparación)
    def canciones_de(self, artista: str) -> list[str]: ... # D2
    def invertir(self) -> None: ... # D3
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
