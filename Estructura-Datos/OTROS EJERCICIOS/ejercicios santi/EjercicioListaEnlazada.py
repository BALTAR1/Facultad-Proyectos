class Nodo:
    def __init__(self, dato, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente

class Lista:
    def __init__(self, cant=0, cab=None):
        self.__cabeza = cab
        self.__cant=cant

    def Insertar(self, elemento, pos):
        if pos < 0 and pos > self.__cant:
            raise IndexError("Posición fuera de índice.")
        nuevo_nodo = Nodo(elemento)
        if self.__cant == 0 and pos == 0:
            nuevo_nodo.siguiente = self.__cabeza
            self.__cabeza = nuevo_nodo
            self.__cant += 1
        else:
            actual = self.__cabeza
            for i in range(pos - 1):
                actual = actual.siguiente
            nuevo_nodo.siguiente = actual.siguiente
            actual.siguiente = nuevo_nodo

            self.__cant += 1


    def Suprimir(self, pos):
        if self.__cabeza is None: 
            print("La lista está vacía.")
            return
        if 1<=pos or pos<=self.__cant:
            actual = self.__cabeza
            for i in range(pos-1):
                actual=actual.siguiente
            actual.siguiente=actual.siguiente.siguiente
            self.__cant-=1
        else:
            raise IndexError("Posición fuera de índice.")

    def Recuperar(self, indice):
        if indice<=0 or indice>=self.__cant:
            raise IndexError("Indice fuera de rango.")
        actual = self.__cabeza
        contador = 0
        while actual:
            if contador == indice:
                return actual.dato
            actual = actual.siguiente
            contador += 1
        print("Índice fuera de rango.")

    def Buscar(self, elemento):
        actual = self.__cabeza
        posicion = 0
        while actual:
            if actual.dato == elemento:
                return posicion
            actual = actual.siguiente
            posicion += 1
        print("El elemento no se encuentra en la lista.")

    def Primer_elemento(self):
        if self.__cabeza:
            return self.__cabeza.dato
        else:
            print("La lista está vacía.")

    def Ultimo_elemento(self):
        actual = self.__cabeza
        if not actual:
            print("La lista está vacía.")
            return None

        while actual.siguiente:
            actual = actual.siguiente
        return actual.dato

    def Siguiente(self, pos):
        actual = self.__cabeza
        contador = 0
        while actual:
            if contador == pos:
                if actual.siguiente:
                    self.__indice_actual = pos + 1
                    return actual.siguiente.dato
                else:
                    print("No hay más elementos siguientes.")
                    return None
            actual = actual.siguiente
            contador += 1

        print("La posición está fuera de rango.")
        return None

    def Anterior(self, pos):
        actual = self.__cabeza
        contador = 0
        while actual:
            if contador == pos:
                if contador > 0:
                    self.__indice_actual = pos - 1
                    return self.Recuperar(pos - 1)
                else:
                    print("No hay más elementos anteriores.")
                    return None
            actual = actual.siguiente
            contador += 1

        print("La posición está fuera de rango.")
        return None

    def Vacia(self):
        if self.__cant==0:
            return True
        else:
            return False

if __name__=="__main__":
    List=Lista()
    List.Insertar(1,0)
    List.Insertar(2,1)
    List.Insertar(3,2)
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