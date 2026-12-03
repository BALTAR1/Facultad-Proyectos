class Nodo:
    __valor = None
    __siguiente = None

    def __init__(self, valor) -> None:
        self.__valor = valor
        self.__siguiente = None

    def get_valor(self):
        return self.__valor

    def set_valor(self, valor):
        self.__valor = valor

    def get_siguiente(self):
        return self.__siguiente

    def set_siguiente(self, siguiente):
        self.__siguiente = siguiente

class PilaEncadenada:
    __cima = None

    def __init__(self) -> None:
        self.__cima = None

    def get_cima(self):
        return self.__cima

    def set_cima(self, cima):
        self.__cima = cima

    def __vacio(self):
        return self.__cima is None
    
    def insertar(self, x):
        nuevo_nodo = Nodo(x)
        nuevo_nodo.set_siguiente(self.get_cima())
        self.set_cima(nuevo_nodo)

    def suprimir(self):
        if not self.__vacio():
            dato = self.get_cima().get_valor()  # Obtenemos el valor del nodo
            self.set_cima(self.get_cima().get_siguiente())  # Movemos la cima al siguiente nodo
            return dato  # Devolvemos solo el valor, no el nodo completo
        else:
            print("La pila está vacía")
            return None
    
    def recorrer(self):
        if not self.__vacio():
            aux = self.get_cima()
            while aux:
                print(aux.get_valor())
                aux = aux.get_siguiente()
        else:
            print("No hay elementos que recorrer")

    def factorial(self, n):
        if n == 0:
            return 1
        else:
            # Insertamos los números en la pila
            while n > 0:
                self.insertar(n)
                n -= 1
            
            resultado = 1  # Iniciamos el acumulador en 1
            
            # Sacamos los elementos de la pila y los multiplicamos
            while not self.__vacio():
                resultado *= self.suprimir()  # Usamos el valor del nodo, no el nodo completo
            
        return resultado

if __name__ == "__main__":
    pila = PilaEncadenada()
    n = 5
    resultado = pila.factorial(n)
    print(f"El factorial de {n} es {resultado}")
