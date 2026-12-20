import random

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




