import numpy as np
class ColaCircular:
    def __init__(self,capacidad):
        self.capacidad = capacidad
        self.cantidad = 0
        self.frente = -1
        self.final = -1
        self.cola = np.empty(capacidad, dtype=int)
    
    def lleno(self):
        if self.cantidad == self.capacidad:
            return True
        return False
    def vacio(self):
        if self.cantidad == 0:
            return True
        return False
    def insertar(self,valor):
        if not self.lleno():
            if self.vacio():
                self.frente = 0
            self.final = (self.final + 1) % self.capacidad
            self.cola[self.final] = valor
            self.cantidad +=1
        else:
            print("Cola llena")
    def suprimir(self):
        if not self.vacio():
            valor = self.cola[self.frente]
            self.frente = (self.frente +1) % self.capacidad
            self.cantidad -=1
            return valor
        else:
            print("Cola vacia")
    def mostrar(self):
        if not self.vacio():
            i = self.frente
            while True:
                print(self.cola[i], end=" ")
                if i == self.final:
                    break
                i = (i + 1) % self.capacidad
            print()
        else:
            print("Cola vacia")