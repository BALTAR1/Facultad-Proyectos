class Nodo:
    """Clase que representa un nodo en la lista encadenada."""
    def __init__(self, valor):
        # Cada nodo tiene un valor (dato) y un enlace al siguiente nodo
        self.valor = valor
        self.siguiente = None