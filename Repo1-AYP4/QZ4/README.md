# Solución – Examen de algoritmos de ordenamiento

## Archivos
- `sorting_exam.py`: implementaciones adaptadas y funciones para resolver los cuatro casos.
- `solucion_examen.ipynb`: examen resuelto, explicación, ejecución y resultados.

## Selección de algoritmos

| Escenario | Algoritmo | Motivo | Complejidad |
|---|---|---|---|
| CryptoTrack | Heap Sort | Rendimiento garantizado en el peor caso; estabilidad no requerida | O(n log n) tiempo, O(1) espacio auxiliar |
| Postulantes | Insertion Sort | Estable y eficiente con datos casi ordenados | O(n) mejor caso; O(n²) peor caso |
| Inventario | Radix Sort (LSD) | Códigos de 12 dígitos y estabilidad requerida | O(d(n + b)); d=12, b=10 |
| Campañas | Bucket Sort | CTR en [0,1], distribución razonablemente uniforme | O(n+k) esperado; O(n²) peor caso |

## Uso

```python
from sorting_exam import (
    resolver_cryptotrack,
    resolver_seleccion,
    resolver_inventario,
    resolver_campanas,
)

resolver_cryptotrack(transacciones)
resolver_seleccion(postulantes)
resolver_inventario(inventario)
resolver_campanas(campanas)
```

Las funciones modifican la lista recibida y la retornan. Se ordenan los registros completos, no se extraen y pierden sus demás campos.

## Detalles importantes
- Heap Sort construye un Max Heap para obtener orden ascendente. No es estable, lo cual es aceptable para CryptoTrack.
- Insertion Sort desplaza mientras la clave anterior sea estrictamente mayor (`>`). No usar `>=`, porque rompería la estabilidad en empates.
- Radix Sort trabaja directamente con cada carácter del código. Así conserva los ceros iniciales y no convierte el código a entero.
- Cada pasada de Radix Sort usa Counting Sort estable, recorriendo la salida de derecha a izquierda.
- Bucket Sort limita el índice con `min(int(ctr * cantidad), cantidad - 1)` para que un CTR igual a `1.0` no intente acceder a una cubeta inexistente.
- Bucket Sort tiene rendimiento esperado cercano a lineal bajo una distribución uniforme, pero su peor caso puede ser cuadrático si muchos elementos caen en una sola cubeta.

## Nota sobre el alcance
La solución sigue las condiciones descritas en el notebook del examen. Los datos de ejemplo son los suministrados allí.
