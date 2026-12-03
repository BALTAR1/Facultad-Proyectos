from Nodo import nodo

class listaOencadenada:
    def __init__(self) -> None:
        self.cabeza = None
        self.contador = 0

    def vacio(self):
        if self.contador == 0:
            return
        
    def insertar(self,x):
        nuevo_nodo = nodo(x)
        if not self.cabeza or self.cabeza.valor >= x:
            nuevo_nodo.siguiente = self.cabeza
            self.cabeza = nuevo_nodo
            self.contador += 1
        else:
            actual = self.cabeza
            while actual and actual.valor < x:
                actual = actual.siguiente
            nuevo_nodo.siguiente = actual.siguiente
            actual.siguiente = nuevo_nodo
            self.contador += 1

    def suprimir(self,x):
        if self.cabeza == x:
            self.cabeza = self.cabeza.siguiente
        else:
            actual = self.cabeza
            while actual and actual.valor == x:
                actual.siguiente = actual.siguiente.siguiente
                self.contador -= 1
            actual = actual.siguiente

    def recuperar(self,p):
        if self.vacio():
            return
        else:
            aux = self.cabeza
            contador = 0
            while aux and contador < p:
                aux = aux.siguiente
                contador += 1
            dato = aux.valor
        return dato
    
    def obtener(self,x):
        if self.vacio():
            return
        else:
            actual = self.cabeza
            posicion = 0
            while actual and actual.valor != x:
                actual = actual.siguiente
                posicion += 1
            p = posicion
        return posicion
    
    def ultimo(self):
        if self.vacio():
            return
        else:
            actual = self.cabeza
            while actual:
                actual = actual.siguiente
        return actual.valor

