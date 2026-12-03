class Nodo:
    def __init__(self, clave):
        self.__clave = clave
        self.__hijo_izquierdo = None
        self.__hijo_derecho = None
        self.__balance = 0

class ArbolAVL:
    def __init__(self):
        self.raiz = None

    def insertar(self, clave):
        altura = [0]
        if raiz is None:
            raiz = Nodo(clave)
            altura[0] = 1
        elif clave < raiz.__clave:
            raiz.__hijo_izquierdo = self.insertar(raiz.__hijo_izquierdo, clave, altura)
            if altura[0]:
                raiz.__balance = self.actualizar_balance(raiz)
                if raiz.__balance < -1:
                    raiz = self.balancear_izquierda(raiz)
                altura[0] = 0
        else:
            raiz.__hijo_derecho = self.insertar(raiz.__hijo_derecho, clave, altura)
            if altura[0]:
                raiz.__balance = self.actualizar_balance(raiz)
                if raiz.__balance > 1:
                    raiz = self.balancear_derecha(raiz)
                altura[0] = 0
        return raiz

    def actualizar_balance(self, nodo):
        balance = 0
        if nodo.__hijo_izquierdo is not None:
            balance -= self.obtener_altura(nodo.__hijo_izquierdo)
        if nodo.__hijo_derecho is not None:
            balance += self.obtener_altura(nodo.__hijo_derecho)
        return balance

    def obtener_altura(self, nodo):
        return max(self.obtener_altura(nodo.__hijo_izquierdo), self.obtener_altura(nodo.__hijo_derecho)) + 1

    def balancear_izquierda(self, nodo):
        if nodo.__hijo_izquierdo.__balance <= 0:
            nuevo_raiz = nodo.__hijo_izquierdo
            nodo.__hijo_izquierdo = nuevo_raiz.__hijo_derecho
            nuevo_raiz.__hijo_derecho = nodo
            nodo.__balance = 0
            return nuevo_raiz
        else:
            nuevo_raiz = nodo.__hijo_izquierdo.__hijo_derecho
            nodo.__hijo_izquierdo.__hijo_derecho = nuevo_raiz.__hijo_izquierdo
            nuevo_raiz.__hijo_izquierdo = nodo.__hijo_izquierdo
            nodo.__hijo_izquierdo = nuevo_raiz.__hijo_derecho
            nuevo_raiz.__hijo_derecho = nodo
            
            if nuevo_raiz.__balance == -1:
                nodo.__balance = 1
            else:
                nodo.__balance = 0
            if nuevo_raiz.__balance == 1:
                nodo.__hijo_izquierdo.__balance = -1
            else:
                nodo.__hijo_izquierdo.__balance = 0
            return nuevo_raiz

    def balancear_derecha(self, nodo):
        if nodo.__hijo_derecho.__balance >= 0:
            nuevo_raiz = nodo.__hijo_derecho
            nodo.__hijo_derecho = nuevo_raiz.__hijo_izquierdo
            nuevo_raiz.__hijo_izquierdo = nodo
            nodo.__balance = 0
            return nuevo_raiz
        else:
            nuevo_raiz = nodo.__hijo_derecho.__hijo_izquierdo
            nodo.__hijo_derecho.__hijo_izquierdo = nuevo_raiz.__hijo_derecho
            nuevo_raiz.__hijo_derecho = nodo.__hijo_derecho
            nodo.__hijo_derecho = nuevo_raiz.__hijo_izquierdo
            nuevo_raiz.__hijo_izquierdo = nodo
            
            if nuevo_raiz.__balance == 1:
                nodo.__balance = -1
            else:
                nodo.__balance = 0
            if nuevo_raiz.__balance == -1:
                nodo.__hijo_derecho.__balance = 1
            else:
                nodo.__hijo_derecho.__balance = 0
            return nuevo_raiz

def main():
 arbol = ArbolAVL()
 claves = [5, 3, 7, 2, 4, 6, 8]
 for clave in claves:
    arbol.insertar(clave)
    print("Árbol AVL construido con éxito!")

if __name__ == "__main__":
    main()
    
