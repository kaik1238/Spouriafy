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


def busqueda_secuencial(v: list, id: str): ... # E3
def busqueda_binaria_iter(v: list, id: str): ... # E2
def busqueda_binaria_rec(v: list, id: str, ini: int, fin: int): ... # D4
