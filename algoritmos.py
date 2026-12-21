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

