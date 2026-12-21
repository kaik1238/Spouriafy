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

    def insertar_final(self, dato) -> Nodo:
        # creamos el nodo nuevo con el dato recibido
        nuevo = Nodo(dato)
        # si esta vacia el nuevo nodo pasa a ser primero y utlimo
        if self.es_vacia() == True:
            self.primero = nuevo
            self.ultimo = nuevo
        else:
            # enganchamos el nuevo detras del que era el ultimo
            nuevo.ant = self.ultimo
            self.ultimo.sig = nuevo
            # actualizamos la referencia al final de la lista
            self.ultimo = nuevo
        # sumamos uno al contador de elementos y devolvemos el nodo
        self.n = self.n + 1
        return nuevo

    def insertar_despues(self, nodo: Nodo, dato) -> Nodo:
        # primer caso borde cuando la lista esta vacia
        if self.es_vacia():
            # si esta vacia no nos pueden pasar un nodo concreto
            if nodo is not None:
                raise ValueError("La lista esta vacia")
            nuevo = Nodo(dato)
            self.primero = nuevo
            self.ultimo = nuevo
            self.n = 1
            return nuevo

        # si la lista tiene cosas el nodo de referencia no puede ser vacio ni ajeno
        if nodo is None:
            raise ValueError("El nodo no puede ser None")
        if nodo is not self.ultimo and nodo.sig is None:
            raise ValueError("El nodo no pertenece a la lista")

        # creamos el nuevo nodo que vamos a meter detras
        nuevo = Nodo(dato)
        # segundo caso borde insertar justo detras del ultimo nodo
        if nodo is self.ultimo:
            nuevo.ant = nodo
            nodo.sig = nuevo
            self.ultimo = nuevo
        # tercer caso borde insertar en medio entre dos nodos
        else:
            nuevo.ant = nodo
            nuevo.sig = nodo.sig
            nodo.sig.ant = nuevo
            nodo.sig = nuevo

        # aumentamos el tamano de la lista y devolvemos el nodo creado
        self.n += 1
        return nuevo

    def insertar_en(self, i: int, dato) -> Nodo:
        # comprobamos que el indice pedido este dentro de los limites validos
        if i < 0 or i > self.n:
            raise IndexError("Posicion fuera de rango")

        # si piden al final o la lista esta vacia reutilizamos insertar al final
        if i == self.n:
            return self.insertar_final(dato)

        # si piden en la posicion cero ponemos el nodo delante del primero
        if i == 0:
            nuevo = Nodo(dato)
            nuevo.sig = self.primero
            self.primero.ant = nuevo
            self.primero = nuevo
            self.n = self.n + 1
            return nuevo

        # avanzamos desde el principio asta llegar al nodo anterior a esa posicion
        actual = self.primero
        pos = 0
        while pos < i - 1:
            actual = actual.sig
            pos = pos + 1
        # insertamos justo detras de ese nodo aprovechando el metodo anterior
        return self.insertar_despues(actual, dato)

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
