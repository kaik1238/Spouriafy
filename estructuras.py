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

    def eliminar(self, nodo: Nodo) -> None:
        # no se puede borrar nada si la lista esta vacia
        if self.es_vacia():
            raise IndexError("La lista esta vacia")
        # comprobamos que nos hayan pasado un nodo valido de la lista
        if nodo is None:
            raise ValueError("El nodo no puede ser None")
        if nodo is not self.primero and nodo is not self.ultimo:
            if nodo.ant is None or nodo.sig is None:
                raise ValueError("El nodo no pertenece a la lista")

        # primer caso borde el nodo es el unico que hay en la lista
        if nodo is self.primero and nodo is self.ultimo:
            self.primero = None
            self.ultimo = None
        # segundo caso borde borramos el primer nodo
        elif nodo is self.primero:
            self.primero = nodo.sig
            self.primero.ant = None
        # tercer caso borde borramos el ultimo nodo
        elif nodo is self.ultimo:
            self.ultimo = nodo.ant
            self.ultimo.sig = None
        # cuarto caso borde borramos un nodo que esta en medio
        else:
            nodo.ant.sig = nodo.sig
            nodo.sig.ant = nodo.ant

        # ponemos ant y sig a None para no dejar enlaces sueltos en memora
        nodo.ant = None
        nodo.sig = None
        # restamos uno al contador total de canciones
        self.n -= 1

    def buscar(self, id: str) -> Nodo | None:
        # busqueda secuencial empezando siempre por el primer nodo
        actual = self.primero
        while actual is not None:
            # miramos si el dato es un objeto cancion con atributo id
            if hasattr(actual.dato, "id"):
                # si esta repetida devolvemos siempre la primer aparicion
                if actual.dato.id == id:
                    return actual
            elif actual.dato == id:
                return actual
            # pasamos al siguiente nodo de la lista
            actual = actual.sig
        # si llegamos al final sin encontrarlo devolvemos None
        return None

    def indice(self, nodo: Nodo) -> int:
        # si nos pasan None directamente lanzamos error
        if nodo is None:
            raise ValueError("El nodo no puede ser None")
        # recorremos desde el inicio contando posiciones desde cero
        aux = self.primero
        pos = 0
        while aux is not None:
            # comparamos identidad con is para distinguir canciones repetidas
            if aux is nodo:
                return pos
            aux = aux.sig
            pos = pos + 1
        # si termina el bucle es que ese nodo no estaba en la lista
        raise ValueError("El nodo no pertenece a la lista")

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
