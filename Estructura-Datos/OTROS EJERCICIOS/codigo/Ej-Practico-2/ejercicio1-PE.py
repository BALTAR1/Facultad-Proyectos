
class Nodo:
    def __init__(self, dato):
        self.__dato = dato
        self.__siguiente = None

    def get_dato(self):
        return self.__dato
    
    def set_dato(self, dato):
        self.__dato = dato
    
    def get_siguiente(self):
        return self.__siguiente
    
    def set_siguiente(self, siguiente):
        self.__siguiente = siguiente

class PilaEncadenada:
    def __init__(self):
        self.__tope = None
        self.__cant = 0
    
    def get_cant(self):
        return self.__cant

    def vacia(self):
        return self.__tope is None
    
    def insertar(self, x):
        nuevo_nodo = Nodo(x)
        nuevo_nodo.set_siguiente(self.__tope)  
        self.__tope = nuevo_nodo
        self.__cant += 1
        return x

    def suprimir(self):
        if self.vacia():
            print("Pila vacía")
            return None
        else:
            dato = self.__tope.get_dato() 
            self.__tope = self.__tope.get_siguiente()
            self.__cant -= 1
            print("dato eliminado :",dato)
        
    def mostrar(self):
        if not self.vacia():
            actual = self.__tope
            while actual is not None:
                print(actual.get_dato()) 
                actual = actual.get_siguiente()
  

if __name__=='__main__':
    pila = PilaEncadenada()
    pila.insertar2(1)
    pila.insertar2(2)
    pila.insertar2(3)
    pila.mostrar()  # Muestra: 3, 2, 1
    print("Cantidad de nodos",pila.get_cant())
    pila.suprimir()  # Elimina 3
    pila.mostrar()  # Muestra: 2, 1
    print("Cantidad de nodos",pila.get_cant())




   