import random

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
        # Version iterativa para comparar tiempos con la recursiva
        total = 0  # acumulador con los segundos totales
        actual = self.primero  # puntero para ir recorriendo desde el principio
        while actual is not None:  # mientras queden nodos por mirar
            total = total + actual.dato.duracion  # sumamos la duracion de esta cancion
            actual = actual.sig  # saltamos al siguiente nodo
        return total
    def canciones_de(self, artista: str) -> list[str]: # D2
        # Lista auxiliar permitida para ir guardando los id en el orden de la lista
        resultado = []
        self._canciones_de_rec(self.primero, artista, resultado)  # empezamos por el primero
        return resultado

    def _canciones_de_rec(self, nodo: Nodo, artista: str, resultado: list[str]) -> None:
        # Caso base: si llegamos al final (None), ya no hay mas canciones
        if nodo is None:
            return
        # Si coincide el artista, metemos su id antes de seguir para respetar el orden
        if nodo.dato.artista == artista:
            resultado.append(nodo.dato.id)
        # Caso general: pasamos al siguiente nodo
        self._canciones_de_rec(nodo.sig, artista, resultado)
    def invertir(self) -> None: # D3
        # Si esta vacia o tiene 1 nodo, invertirla no cambia nada
        if self.n <= 1:
            return
        # Intercambiamos ant y sig en cada nodo recursivamente
        self._invertir_rec(self.primero)
        # Al final intercambiamos los extremos primero y ultimo con una auxiliar
        aux = self.primero
        self.primero = self.ultimo
        self.ultimo = aux

    def _invertir_rec(self, nodo: Nodo) -> None:
        # Caso base: si llegamos al final de la lista paramos
        if nodo is None:
            return
        # Guardamos el siguiente original porque si no al pisar nodo.sig lo perderiamos
        siguiente_original = nodo.sig
        nodo.sig = nodo.ant  # el que iba delante ahora va detras
        nodo.ant = siguiente_original  # y el que iba detras ahora va delante
        # Caso general: seguimos por el siguiente nodo original
        self._invertir_rec(siguiente_original)

    def _mover_despues(self, nodo: Nodo, pos: Nodo) -> None:
        # 1. Desenganchamos el nodo de su sitio actual sin borrar nada
        nodo.ant.sig = nodo.sig  # el anterior pasa a apuntar al siguiente
        if nodo.sig is not None:
            nodo.sig.ant = nodo.ant  # si habia siguiente, su ant apunta al anterior
        else:
            self.ultimo = nodo.ant  # si era el ultimo, actualizamos self.ultimo
        # 2. Si pos es None, este nodo es el mas pequeño y pasa a ser primero
        if pos is None:
            nodo.ant = None  # al ser primero no tiene nada delante
            nodo.sig = self.primero  # detras suyo va el antiguo primero
            self.primero.ant = nodo  # el antiguo primero apunta hacia atras al nodo
            self.primero = nodo  # actualizamos la cabeza de la lista
        else:
            # Si no, lo metemos justo detras de pos (entre pos y pos.sig)
            nodo.ant = pos  # delante tiene a pos
            nodo.sig = pos.sig  # detras tiene al que iba despues de pos
            pos.sig.ant = nodo  # ese siguiente ahora apunta hacia atras al nodo
            pos.sig = nodo  # y pos apunta hacia delante al nodo

    def ordenar_insercion(self, clave) -> None: # F2
        # Si la lista tiene 0 o 1 elemento ya esta ordenada
        if self.n <= 1:
            return
        actual = self.primero.sig  # empezamos por el segundo nodo
        while actual is not None:
            siguiente = actual.sig  # guardamos el siguiente por si actual cambia de sitio
            clave_actual = clave(actual.dato)  # valor por el que vamos a comparar
            pos = actual.ant  # miramos hacia atras para buscar donde va
            # Usamos < estricto para que si empatan no se adelanten (orden estable)
            while pos is not None and clave_actual < clave(pos.dato):
                pos = pos.ant  # seguimos yendo hacia atras mientras sea menor
            # Si pos se ha movido de sitio, reenganchamos actual detras de pos
            if pos is not actual.ant:
                self._mover_despues(actual, pos)
            actual = siguiente  # seguimos con el siguiente nodo que faltaba por mirar

    def _dividir_mitad(self, cabeza: Nodo):
        # Partimos la lista en dos mitades usando punteros lento y rapido
        lento = cabeza  # avanza de uno en uno
        rapido = cabeza.sig  # avanza de dos en dos
        while rapido is not None and rapido.sig is not None:
            lento = lento.sig  # paso normal
            rapido = rapido.sig.sig  # paso doble
        # Donde se queda lento cortamos la lista en dos trozos
        segunda = lento.sig  # inicio de la mitad derecha
        lento.sig = None  # cerramos la mitad izquierda con None
        return cabeza, segunda

    def _mezclar_iterativo(self, izq: Nodo, der: Nodo, clave):
        if izq is None: return der  # si falta un lado devolvemos el otro
        if der is None: return izq
        if clave(izq.dato) <= clave(der.dato):  # <= en izq para no perder el orden si empatan
            inicio, izq = izq, izq.sig
        else:
            inicio, der = der, der.sig
        cola = inicio  # puntero que va enganchando el siguiente mas pequeño
        while izq is not None and der is not None:
            if clave(izq.dato) <= clave(der.dato):  # mismo <= para mantener estabilidad
                cola.sig, izq = izq, izq.sig
            else:
                cola.sig, der = der, der.sig
            cola = cola.sig  # movemos el final al nodo recien enganchado
        if izq is not None:  # pegamos lo que haya sobrado de uno de los dos lados
            cola.sig = izq
        else:
            cola.sig = der
        return inicio

    def _merge_rec(self, cabeza: Nodo, clave):
        if cabeza is None or cabeza.sig is None:  # caso base: 0 o 1 nodo ya esta ordenado
            return cabeza
        izq, der = self._dividir_mitad(cabeza)  # partimos la lista en dos mitades
        izq = self._merge_rec(izq, clave)  # ordenamos la mitad izquierda
        der = self._merge_rec(der, clave)  # ordenamos la mitad derecha
        return self._mezclar_iterativo(izq, der, clave)  # juntamos las dos mitades

    def ordenar_merge(self, clave) -> None: # F3, D5
        if self.n <= 1:  # si hay 0 o 1 cancion no hace falta hacer nada
            return
        self.primero = self._merge_rec(self.primero, clave)  # ordenamos por enlaces sig
        actual = self.primero  # ahora reconstruimos los enlaces ant y ultimo
        anterior = None
        while actual is not None:
            actual.ant = anterior  # enlazamos hacia atras con el nodo anterior
            anterior = actual  # guardamos el actual como anterior para el siguiente
            actual = actual.sig  # avanzamos al siguiente nodo
        self.ultimo = anterior  # el ultimo nodo del recorrido es el final de la lista

    def orden_aleatorio(self) -> list: # Extra ALEATORIO (Fisher-Yates)
        # Metemos las referencias a los nodos en un array auxiliar sin tocar la lista
        nodos = []
        actual = self.primero  # empezamos por el primer nodo
        while actual is not None:
            nodos.append(actual)  # guardamos la referencia al nodo
            actual = actual.sig
        # Barajamos el array desde el final hacia el principio (Fisher-Yates)
        i = len(nodos) - 1
        while i > 0:
            j = random.randint(0, i)  # posicion aleatoria entre 0 e i incluidos
            nodos[i], nodos[j] = nodos[j], nodos[i]  # intercambiamos las referencias
            i = i - 1
        return nodos  # orden barajado listo para sonar sin repetir ninguna

class NodoSimple:
    """Nodo enlazado simple utilizado por Pila y Cola."""

    def __init__(self, dato, sig=None):
        self.dato = dato
        self.sig = sig


class Pila:
    """Pila LIFO enlazada simple con puntero a la cima (operaciones O(1))."""

    def __init__(self):
        self._cima = None

    def apilar(self, x) -> None:
        """Inserta el elemento x en la cima de la pila."""
        nuevo = NodoSimple(x, self._cima)
        self._cima = nuevo

    def desapilar(self):
        """Elimina y devuelve el elemento de la cima; lanza IndexError si está vacía."""
        if self.es_vacia():
            raise IndexError("Pila vacía")
        nodo = self._cima
        dato = nodo.dato
        self._cima = nodo.sig
        nodo.sig = None
        return dato

    def cima(self):
        """Devuelve el elemento de la cima sin eliminarlo; lanza IndexError si está vacía."""
        if self.es_vacia():
            raise IndexError("Pila vacía")
        return self._cima.dato

    def es_vacia(self) -> bool:
        """Indica si la pila no contiene elementos."""
        return self._cima is None


class Cola:
    """Cola FIFO enlazada simple con punteros frente y final (operaciones O(1))."""

    def __init__(self):
        self._frente = None
        self._final = None
        self.n = 0

    def encolar(self, x) -> None:
        """Añade el elemento x al final de la cola."""
        nuevo = NodoSimple(x)
        if self.es_vacia():
            # Caso borde: al encolar en cola vacía, frente y final apuntan al mismo nodo
            self._frente = nuevo
            self._final = nuevo
        else:
            self._final.sig = nuevo
            self._final = nuevo
        self.n = self.n + 1

    def desencolar(self):
        """Elimina y devuelve el elemento del frente; lanza IndexError si está vacía."""
        if self.es_vacia():
            raise IndexError("Cola vacía")
        nodo = self._frente
        dato = nodo.dato
        self._frente = nodo.sig
        if self._frente is None:
            # Caso borde: al sacar el último elemento, final también debe quedar en None
            self._final = None
        nodo.sig = None
        self.n = self.n - 1
        return dato

    def frente(self):
        """Devuelve el elemento del frente sin eliminarlo; lanza IndexError si está vacía."""
        if self.es_vacia():
            raise IndexError("Cola vacía")
        return self._frente.dato

    def es_vacia(self) -> bool:
        """Indica si la cola no contiene elementos."""
        return self.n == 0

    def __len__(self) -> int:
        """Devuelve el número de elementos almacenados en la cola."""
        return self.n


# =============================================================================
# AMPLIACIÓN OPCIONAL: HISTORIAL LIMITADO (últimas N canciones)
# =============================================================================
# Análisis para el informe: ¿sigue siendo una Pila la estructura adecuada?
#
# - En el historial ilimitado obligatorio (B4), solo necesitamos apilar la
#   canción más reciente y consultar/extraer desde la cima: una Pila enlazada
#   simple resuelve todas las operaciones en O(1).
# - Cuando limitamos el historial a las últimas N canciones, al insertar una
#   canción nueva con el historial lleno hay que descartar la más antigua (el
#   fondo de la pila).
# - En una Pila enlazada simple, los punteros solo apuntan desde la cima hacia
#   el fondo: descartar el elemento más antiguo exige recorrer hasta el
#   penúltimo nodo, lo que cuesta O(N) en cada inserción cuando está lleno.
#   Incluso añadir un puntero al fondo no basta, porque al borrar el último
#   nodo necesitamos acceder al anterior para actualizar dicho puntero.
# - Por tanto, una Pila simple deja de ser la estructura óptima. En su lugar
#   conviene una estructura doblemente enlazada (ColaDoble / ListaDoble) usando
#   Nodo (con referencias ant y sig) y punteros a ambos extremos (_cima para la
#   canción más reciente y _fondo para la más antigua):
#     * apilar (insertar en _cima):        O(1)
#     * descartar el más antiguo (_fondo): O(1) gracias a _fondo.ant
#     * desapilar / cima / fondo / len:    O(1)
# - Como alternativa con array circular de tamaño fijo N también se lograría
#   O(1) amortizado/exacto en ambos extremos con menos memoria por elemento
#   (sin punteros ant/sig), pero dentro de las normas de estructuras enlazadas
#   propias la lista doblemente enlazada / cola doble es la elección adecuada.
#   Nota: el historial obligatorio de B4 (Pila) se mantiene intacto.
# =============================================================================


class HistorialLimitado:
    """Historial acotado a las N canciones más recientes (doblemente enlazado).

    Todas las operaciones son O(1): se inserta y consulta por _cima (la más
    reciente) y, si se supera la capacidad, se descarta por _fondo (la más
    antigua).
    """

    def __init__(self, capacidad: int):
        if isinstance(capacidad, bool) or not isinstance(capacidad, int) or capacidad <= 0:
            raise ValueError("La capacidad debe ser un entero mayor que 0")
        self.capacidad = capacidad
        self._cima = None
        self._fondo = None
        self.n = 0

    def apilar(self, x) -> None:
        """Añade x como elemento más reciente y descarta el más antiguo si supera capacidad."""
        nuevo = Nodo(x)
        if self.es_vacia():
            self._cima = nuevo
            self._fondo = nuevo
            self.n = 1
            return

        nuevo.sig = self._cima
        self._cima.ant = nuevo
        self._cima = nuevo
        self.n = self.n + 1

        if self.n > self.capacidad:
            # Descartamos el nodo más antiguo (_fondo) en O(1)
            antiguo = self._fondo
            self._fondo = antiguo.ant
            self._fondo.sig = None
            antiguo.ant = None
            antiguo.sig = None
            self.n = self.n - 1

    def desapilar(self):
        """Elimina y devuelve el elemento más reciente; lanza IndexError si está vacío."""
        if self.es_vacia():
            raise IndexError("Historial vacío")
        nodo = self._cima
        dato = nodo.dato
        if self._cima is self._fondo:
            self._cima = None
            self._fondo = None
        else:
            self._cima = nodo.sig
            self._cima.ant = None
        nodo.ant = None
        nodo.sig = None
        self.n = self.n - 1
        return dato

    def cima(self):
        """Devuelve el elemento más reciente sin eliminarlo; IndexError si vacío."""
        if self.es_vacia():
            raise IndexError("Historial vacío")
        return self._cima.dato

    def fondo(self):
        """Devuelve el elemento más antiguo sin eliminarlo; IndexError si vacío."""
        if self.es_vacia():
            raise IndexError("Historial vacío")
        return self._fondo.dato

    def es_vacia(self) -> bool:
        """Indica si el historial no contiene elementos."""
        return self.n == 0

    def __len__(self) -> int:
        """Devuelve el número de elementos almacenados actualmente."""
        return self.n

