class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None

class Pila:
    def __init__(self):
        self.cima = None

    def push(self, valor):
        # Creamos un nuevo nodo con el valor dado
        nuevo_nodo = Nodo(valor)
        # Lo agregamos a la cima de la pila
        nuevo_nodo.siguiente = self.cima
        self.cima = nuevo_nodo

    def pop(self):
        if self.cima is None:
            raise ValueError("Pila vacía")
        # Sacamos el valor de la cima de la pila
        valor = self.cima.valor
        # Actualizamos la cima de la pila
        self.cima = self.cima.siguiente
        return valor

    def __str__(self):
        # Mostramos la pila como una cadena
        cadena = ""
        nodo_actual = self.cima
        while nodo_actual is not None:
            cadena += str(nodo_actual.valor) + " "
            nodo_actual = nodo_actual.siguiente
        return cadena

def factorial(n, pila):
    # Agregamos el valor de n a la pila
    pila.push(n)
    print("Pila:", pila)
    if n == 0:
        return 1
    else:
        # Llamada recursiva con n-1 y la misma pila
        return n * factorial(n-1, pila)

def simulate_stack():
    n = 5
    pila = Pila()
    result = factorial(n, pila)
    print("Factorial de", n, "es", result)

if __name__ == '__main__':
    simulate_stack()