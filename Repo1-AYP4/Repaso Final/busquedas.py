def busqueda_lineal(datos, objetivo):
    for i, valor in enumerate(datos):
        if valor == objetivo: return i
    return -1

def busqueda_binaria(datos, objetivo, descendente=False):
    """O(log n); lista debe estar ordenada según descendente."""
    izq, der = 0, len(datos)-1
    while izq <= der:
        m = (izq+der)//2
        if datos[m] == objetivo: return m
        if not descendente:
            if datos[m] < objetivo: izq = m+1
            else: der = m-1
        else:
            if datos[m] > objetivo: izq = m+1
            else: der = m-1
    return -1
