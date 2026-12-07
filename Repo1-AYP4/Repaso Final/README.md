# Kit de consulta — Algoritmos 4
Python estándar, sin dependencias externas. Ejecuta `python probar_todo.py`.

- `estructuras.py`: pila, cola FIFO, cola circular y lista enlazada.
- `expresiones.py`: infija a postfija y evaluación postfija.
- `regex_ejemplos.py`: patrones y validaciones.
- `busquedas.py`: lineal y binaria ascendente/descendente.
- `ordenamientos.py`: Bubble, Insertion, Selection, Merge, Quick, Heap, Counting, Radix y Bucket.
- `conjuntos_indice.py`: conjuntos, índice invertido y operaciones booleanas.
- `complejidad.md`: tabla Big O y criterios para elegir.
- `probar_todo.py`: pruebas rápidas.

Las funciones de ordenamiento retornan una nueva lista. Búsqueda binaria requiere datos ordenados. Radix para enteros requiere no negativos; `radix_sort_cadenas` conserva ceros iniciales. Bucket está diseñado para claves en [0,1], con O(n+k) esperado bajo distribución uniforme y O(n²) posible en peor caso. Adapta las claves/campos al enunciado exacto.
