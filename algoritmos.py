def ordenar_insercion_array(v: list, clave) -> None: # F1
    """Ordena in-place la lista v mediante inserción estable usando clave(elem)."""
    i = 1
    while i < len(v):
        actual = v[i]
        clave_actual = clave(actual)
        j = i - 1
        # Usamos > estricto para respetar el orden relativo en empates (estable)
        while j >= 0 and clave(v[j]) > clave_actual:
            v[j + 1] = v[j]
            j = j - 1
        v[j + 1] = actual
        i = i + 1


def busqueda_secuencial(v: list, id: str): # E3
    """Recorre v buscando elem.id == id; devuelve el objeto o None si no existe."""
    i = 0
    while i < len(v):
        if v[i].id == id:
            return v[i]
        i = i + 1
    return None


def busqueda_binaria_iter(v: list, id: str): # E2
    """Búsqueda binaria iterativa sobre v ordenado por id; devuelve el objeto o None."""
    ini = 0
    fin = len(v) - 1
    while ini <= fin:
        mid = (ini + fin) // 2
        if v[mid].id == id:
            return v[mid]
        elif id < v[mid].id:
            fin = mid - 1
        else:
            ini = mid + 1
    return None


def busqueda_binaria_rec(v: list, id: str, ini: int, fin: int): # D4
    """Búsqueda binaria recursiva en el rango [ini, fin]; devuelve el objeto o None."""
    if len(v) == 0 or ini > fin:
        return None
    mid = (ini + fin) // 2
    if v[mid].id == id:
        return v[mid]
    elif id < v[mid].id:
        return busqueda_binaria_rec(v, id, ini, mid - 1)
    else:
        return busqueda_binaria_rec(v, id, mid + 1, fin)


def _mediana_de_tres(v: list, ini: int, fin: int, clave):
    """Devuelve la clave mediana entre ini, mid y fin para evitar el peor caso."""
    mid = (ini + fin) // 2
    a = clave(v[ini])
    b = clave(v[mid])
    c = clave(v[fin])
    if (a <= b and b <= c) or (c <= b and b <= a):
        return b
    elif (b <= a and a <= c) or (c <= a and a <= b):
        return a
    else:
        return c


def _quicksort_rec(v: list, ini: int, fin: int, clave) -> None:
    """Ordena recursivamente el subrango [ini, fin] con partición de Hoare."""
    if ini >= fin:
        return
    pivote = _mediana_de_tres(v, ini, fin, clave)
    i = ini
    j = fin
    while i <= j:
        while clave(v[i]) < pivote:
            i = i + 1
        while clave(v[j]) > pivote:
            j = j - 1
        if i <= j:
            aux = v[i]
            v[i] = v[j]
            v[j] = aux
            i = i + 1
            j = j - 1
    if ini < j:
        _quicksort_rec(v, ini, j, clave)
    if i < fin:
        _quicksort_rec(v, i, fin, clave)


def quicksort_array(v: list, clave) -> None: # Extra
    """Ordena in-place la lista v mediante quicksort (no estable, O(n log n) medio)."""
    if len(v) <= 1:
        return
    _quicksort_rec(v, 0, len(v) - 1, clave)
