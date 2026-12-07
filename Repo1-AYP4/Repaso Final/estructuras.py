from collections import deque

class Pila:
    """LIFO: último en entrar, primero en salir."""
    def __init__(self): self.datos = []
    def push(self, x): self.datos.append(x)
    def pop(self):
        if not self.datos: raise IndexError("pila vacía")
        return self.datos.pop()
    def peek(self):
        if not self.datos: raise IndexError("pila vacía")
        return self.datos[-1]
    def is_empty(self): return not self.datos

class Cola:
    """FIFO: primero en entrar, primero en salir."""
    def __init__(self): self.datos = deque()
    def enqueue(self, x): self.datos.append(x)
    def dequeue(self):
        if not self.datos: raise IndexError("cola vacía")
        return self.datos.popleft()
    def front(self):
        if not self.datos: raise IndexError("cola vacía")
        return self.datos[0]

class ColaCircular:
    """Reserva una posición; capacidad útil = capacidad física - 1."""
    def __init__(self, capacidad):
        if capacidad < 2: raise ValueError("capacidad mínima: 2")
        self.datos = [None] * capacidad
        self.capacidad = capacidad
        self.front = self.rear = 0
    def is_empty(self): return self.front == self.rear
    def is_full(self): return (self.rear + 1) % self.capacidad == self.front
    def enqueue(self, x):
        if self.is_full(): raise OverflowError("cola llena")
        self.datos[self.rear] = x
        self.rear = (self.rear + 1) % self.capacidad
    def dequeue(self):
        if self.is_empty(): raise IndexError("cola vacía")
        x = self.datos[self.front]
        self.datos[self.front] = None
        self.front = (self.front + 1) % self.capacidad
        return x

class Nodo:
    def __init__(self, dato):
        self.dato, self.siguiente = dato, None

class ListaEnlazada:
    def __init__(self): self.cabeza = None
    def insertar_inicio(self, dato):
        nuevo = Nodo(dato); nuevo.siguiente = self.cabeza; self.cabeza = nuevo
    def insertar_final(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None: self.cabeza = nuevo; return
        actual = self.cabeza
        while actual.siguiente: actual = actual.siguiente
        actual.siguiente = nuevo
    def buscar(self, dato):
        actual = self.cabeza
        while actual:
            if actual.dato == dato: return actual
            actual = actual.siguiente
        return None
    def eliminar(self, dato):
        if self.cabeza is None: return False
        if self.cabeza.dato == dato:
            self.cabeza = self.cabeza.siguiente; return True
        anterior, actual = self.cabeza, self.cabeza.siguiente
        while actual:
            if actual.dato == dato:
                anterior.siguiente = actual.siguiente; return True
            anterior, actual = actual, actual.siguiente
        return False
    def recorrer(self):
        salida, actual = [], self.cabeza
        while actual: salida.append(actual.dato); actual = actual.siguiente
        return salida
