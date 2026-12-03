from nodo import Nodo

class Cola:
    def __init__(self):
        self.cant = 0
        self.pr = None
        self.ul = None

    def vacia(self):
        return self.cant == 0

    def insertar(self, x):
        nodo = Nodo(x)
        if self.vacia():
            self.pr = nodo
            self.ul = nodo
        else:
            self.ul.siguiente = nodo
            self.ul = nodo
        self.cant += 1
        return x

    def suprimir(self):
        if self.vacia():
            print("La cola está vacía")
            return 0
        else:
            x = self.pr.item  # Guarda el valor del nodo a eliminar
            if self.pr.siguiente is None:
                # Si la cola solo tiene un elemento, actualiza self.pr y self.ul
                self.pr = None
                self.ul = None
            else:
                self.pr = self.pr.siguiente  # Actualiza el primer nodo de la cola
            self.cant -= 1  # Decrementa la cantidad de elementos en la cola
            return x  # Devuelve el valor del nodo eliminado

    def recuperar_pr(self):
        return self.pr

    def recorrer(self):
        aux = self.pr
        while aux is not None:
            print(aux.item)
            aux = aux.siguiente

if __name__ == "__main__":
    cola = Cola()

    cola.insertar(1)
    cola.insertar(2)
    cola.insertar(3)
    cola.insertar(4)
    cola.insertar(5)

    print("Cola:")
    cola.recorrer()
    
    print("El elemento eliminado sera el 1")
    cola.suprimir()
    
    print("Cola nueva")
    cola.recorrer()

    print("\nSuprimiendo todos los elementos:")
    while not cola.vacia():
        x = cola.suprimir()

    print("\nSuprimiendo elemento de cola vacía:")
    cola.suprimir()