# Chuleta de complejidad

## Estructuras
| Operación | Complejidad |
|---|---:|
| Pila push/pop/peek | O(1) |
| Cola enqueue/dequeue con deque | O(1) |
| Lista enlazada insertar al inicio | O(1) |
| Lista enlazada buscar/recorrer | O(n) |
| Lista enlazada insertar al final sin tail | O(n) |

## Búsquedas
| Método | Requisito | Peor caso |
|---|---|---:|
| Lineal | Ninguno | O(n) |
| Binaria | Lista ordenada | O(log n) |

## Ordenamientos
| Algoritmo | Mejor | Promedio | Peor | Estable |
|---|---:|---:|---:|---|
| Bubble optimizado | O(n) | O(n²) | O(n²) | Sí |
| Insertion | O(n) | O(n²) | O(n²) | Sí |
| Selection | O(n²) | O(n²) | O(n²) | No |
| Merge | O(n log n) | O(n log n) | O(n log n) | Sí |
| Quick | O(n log n) | O(n log n) | O(n²) | No |
| Heap | O(n log n) | O(n log n) | O(n log n) | No |
| Counting | O(n+k) | O(n+k) | O(n+k) | Depende de implementación |
| Radix | O(d(n+b)) | O(d(n+b)) | O(d(n+b)) | Sí si cada pasada es estable |
| Bucket | O(n+k) esperado | O(n+k) esperado | O(n²) posible | Depende de cubetas |

n: elementos; k: rango/cubetas; d: dígitos; b: base.

## Elección rápida
- Casi ordenados + estabilidad: Insertion.
- Peor caso O(n log n), espacio O(1): Heap.
- Peor caso O(n log n) y estabilidad: Merge.
- Enteros de rango pequeño: Counting.
- Códigos de longitud fija: Radix.
- Claves [0,1] uniformes: Bucket.
- Búsqueda rápida en ordenados: binaria.

## Patrones de ciclos
- Un ciclo de n: O(n).
- Dos ciclos anidados de n: O(n²).
- Duplicar/dividir variable hasta n: O(log n).
- Ciclo n con ciclo log n dentro: O(n log n).
