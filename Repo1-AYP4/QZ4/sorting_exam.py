"""
Solución del examen de algoritmos de ordenamiento.

Cada función ordena los registros completos usando una clave (key).
Todas las funciones modifican la lista recibida y también la retornan.
"""

def heap_sort(arr, key=lambda x: x):
    """Heap Sort ascendente. O(n log n) en mejor, promedio y peor caso."""
    n = len(arr)

    def heapify(tam, raiz):
        mayor = raiz
        izquierdo = 2 * raiz + 1
        derecho = 2 * raiz + 2

        if izquierdo < tam and key(arr[izquierdo]) > key(arr[mayor]):
            mayor = izquierdo
        if derecho < tam and key(arr[derecho]) > key(arr[mayor]):
            mayor = derecho

        if mayor != raiz:
            arr[raiz], arr[mayor] = arr[mayor], arr[raiz]
            heapify(tam, mayor)

    # Construir Max Heap.
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # Extraer el máximo y colocarlo al final.
    for final in range(n - 1, 0, -1):
        arr[0], arr[final] = arr[final], arr[0]
        heapify(final, 0)

    return arr


def insertion_sort(arr, key=lambda x: x):
    """Insertion Sort estable. Ideal para listas pequeñas o casi ordenadas."""
    for i in range(1, len(arr)):
        actual = arr[i]
        j = i - 1

        # Usar > y no >= conserva el orden original cuando las claves empatan.
        while j >= 0 and key(arr[j]) > key(actual):
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = actual

    return arr


def radix_sort_codigos(registros):
    """
    Radix Sort estable para códigos de exactamente 12 dígitos.
    Cada registro es una tupla: (codigo, datos).
    Ordena por el código como cadena, conservando ceros a la izquierda.
    """
    if not registros:
        return registros

    for codigo, _ in registros:
        if not isinstance(codigo, str) or len(codigo) != 12 or not codigo.isdigit():
            raise ValueError("Cada código debe ser una cadena de exactamente 12 dígitos.")

    salida = list(registros)

    # LSD Radix: de la última posición (unidades) a la primera.
    for posicion in range(11, -1, -1):
        conteo = [0] * 10

        for codigo, _ in salida:
            digito = int(codigo[posicion])
            conteo[digito] += 1

        # Posiciones acumuladas.
        for i in range(1, 10):
            conteo[i] += conteo[i - 1]

        temporal = [None] * len(salida)

        # Recorrido inverso: hace estable esta pasada.
        for registro in reversed(salida):
            digito = int(registro[0][posicion])
            conteo[digito] -= 1
            temporal[conteo[digito]] = registro

        salida = temporal

    registros[:] = salida
    return registros


def bucket_sort(arr, key=lambda x: x, cantidad_cubetas=None):
    """
    Bucket Sort para claves numéricas en [0, 1].
    Distribuye por rango, ordena cada cubeta y reconstruye la lista.
    Retorna y modifica la lista original.
    """
    if not arr:
        return arr

    valores = [key(elemento) for elemento in arr]
    if any(not isinstance(v, (int, float)) or not 0 <= v <= 1 for v in valores):
        raise ValueError("Las claves de Bucket Sort deben estar en el intervalo [0, 1].")

    n = len(arr)
    cantidad = cantidad_cubetas or n
    cubetas = [[] for _ in range(cantidad)]

    for elemento in arr:
        valor = key(elemento)
        indice = min(int(valor * cantidad), cantidad - 1)  # contempla valor == 1
        cubetas[indice].append(elemento)

    ordenados = []
    for cubeta in cubetas:
        # Insertion Sort local: sencillo y eficiente cuando las cubetas son pequeñas.
        for i in range(1, len(cubeta)):
            actual = cubeta[i]
            j = i - 1
            while j >= 0 and key(cubeta[j]) > key(actual):
                cubeta[j + 1] = cubeta[j]
                j -= 1
            cubeta[j + 1] = actual
        ordenados.extend(cubeta)

    arr[:] = ordenados
    return arr


def resolver_cryptotrack(transacciones):
    """Ordena transacciones por valor USD, de menor a mayor."""
    return heap_sort(transacciones, key=lambda t: t["valor"])


def resolver_seleccion(postulantes):
    """Ordena postulantes por suma de puntajes; es estable ante empates."""
    return insertion_sort(
        postulantes,
        key=lambda p: p["tecnico"] + p["comportamiento"]
    )


def resolver_inventario(inventario):
    """Ordena tuplas (codigo, datos) por el código de 12 dígitos."""
    return radix_sort_codigos(inventario)


def resolver_campanas(campanas):
    """Ordena campañas por CTR ascendente."""
    return bucket_sort(campanas, key=lambda c: c["ctr"])
