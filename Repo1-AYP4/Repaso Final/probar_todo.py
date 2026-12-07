from estructuras import Pila,Cola,ColaCircular,ListaEnlazada
from expresiones import infija_a_postfija,evaluar_postfija,evaluar_infija
from regex_ejemplos import validar_cuatro_digitos,extraer_numeros
from busquedas import busqueda_lineal,busqueda_binaria
from ordenamientos import *
from conjuntos_indice import *

p=Pila(); p.push(1); p.push(2); assert p.pop()==2 and p.peek()==1
q=Cola(); q.enqueue(1); q.enqueue(2); assert q.dequeue()==1
c=ColaCircular(4); c.enqueue(1); c.enqueue(2); assert c.dequeue()==1; c.enqueue(3); assert c.dequeue()==2
l=ListaEnlazada(); l.insertar_final(1); l.insertar_final(2); l.insertar_inicio(0); assert l.recorrer()==[0,1,2]; assert l.eliminar(1)
post=infija_a_postfija("5+3*(8-2)"); assert evaluar_postfija(post)==23; assert evaluar_infija("(10-4)/2")==3
assert validar_cuatro_digitos("2026") and not validar_cuatro_digitos("2A26")
assert extraer_numeros("A12 B345")==["12","345"]
assert busqueda_lineal([3,5,7],5)==1 and busqueda_binaria([1,3,5,7],7)==3
datos=[5,1,4,2,8,2]; esperado=sorted(datos)
for f in [bubble_sort,insertion_sort,selection_sort,merge_sort,quick_sort,heap_sort,counting_sort]: assert f(datos)==esperado
assert radix_sort([53,2,19,0,100])==[0,2,19,53,100]
assert radix_sort_cadenas(["0012","0003","0100"])==["0003","0012","0100"]
assert bucket_sort([.7,.1,1.,0.,.4])==[0.,.1,.4,.7,1.]
a,b={1,2,3},{3,4}; assert union(a,b)=={1,2,3,4}; assert interseccion(a,b)=={3}; assert diferencia(a,b)=={1,2}; assert diferencia_simetrica(a,b)=={1,2,4}
idx=construir_indice({1:"Python Java",2:"Python",3:"Java"}); assert python_and_not_java(idx)=={2}
print("Todas las pruebas pasaron correctamente.")
