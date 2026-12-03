import numpy as np
class Lista:
    def __init__(self, max=4, ul=-1):
        self.__Lista=np.empty(max, dtype=int)
        self.__ult=ul
        self.__cantidad=max
    
    def Insertar(self, elemento, pos):
        if 1 <= pos and pos <= self.__cantidad + 1:
            if self.__ult == self.__cantidad - 1:
                raise IndexError("La lista está llena y no se puede insertar más elementos")
            # Desplazo elementos
            for i in range(self.__ult, pos - 1, -1):
                self.__Lista[i + 1] = self.__Lista[i]
            # Insertar el nuevo elemento en la posición especificada
            self.__Lista[pos - 1] = elemento
            self.__ult += 1
        else:
            raise IndexError("Índice fuera de rango.")
        
    def Suprimir(self, pos):
        if 1<=pos and pos<=self.__cantidad:
            self.__Lista=np.delete(self.__Lista, pos-1)
            self.__cantidad-=1
        else:
            raise IndexError("Indice fuera de rango.")
        
    def Recuperar(self, indice):
        if 0 <= indice <= len(self.__Lista):
            return self.__Lista[indice]
        else:
            print("Indice fuera de rango.")
        
    def Buscar(self, elemento):
        pos=0
        for i in range(len(self.__Lista)):
            if elemento==self.__Lista[i]:
                return pos
            i+=1
        else:
            print("El elemento no se encuentra en la lista.")

    def Primer_elemento(self):
        if len(self.__Lista)>0:
            return self.__Lista[0]
        else:
            print("La lista está vacía")

    def Ultimo_elemento(self):
        if len(self.__Lista)>0:
            return self.__Lista[self.__ult]
        else:
            print("La lista está vacía")

    def Siguiente(self, pos):
        if 0<=pos<len(self.__Lista):
            pos+=1
            return self.__Lista[pos]
        else:
            return print("La posición está fuera de rango.")
    
    def Anterior(self, pos):
        if 0<pos<=len(self.__Lista):
            pos-=1
            return self.__Lista[pos]
        else:
            print("La posición está fuera de rango.")
            
    def Vacia(self):
        if len(self.__Lista)>0:
            return True
        else:
            return False


if __name__=="__main__":
    List=Lista()
    List.Insertar(1, 1)
    List.Insertar(5, 2)
    List.Insertar(7, 3)
    List.Insertar(7, 3)

    pos=int(input("Ingrese la posición que quiere para recuperar el elemento: "))
    print(f"El elemento recuperado es: {List.Recuperar(pos)} ")
    elemento=int(input("Ingrese el elemento para recuperar la posición: "))
    print(f"El elemento se encuentra en la posición: {List.Buscar(elemento)}")
    print(f"El primer elemento es: {List.Primer_elemento()}")
    print(f"El ultimo elemento es: {List.Ultimo_elemento()}")
    siguiente=int(input("Ingrese una posición para averiguar el siguiente: "))
    print(f"El elemento siguiente a la posición {siguiente} es:{List.Siguiente(siguiente)} ")
    anterior=int(input("Ingrese una posición para averiguar el anterior: "))
    print(f"El elemento anterior a la posición {anterior} es:{List.Anterior(anterior)} ")
    List.Vacia()




