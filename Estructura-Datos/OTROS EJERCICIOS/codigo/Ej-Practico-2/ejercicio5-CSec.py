import numpy as np

class ColaSecuencialNP:
    def __init__(self, capacidad):
        self.__capacidad = capacidad
        self.__dato = np.empty(capacidad, dtype=int)
        self.__cabeza = 0
        self.__final = -1
        self.__tamano = 0

    def vacia(self):
        return self.__tamano == 0

    def llena(self):
        return self.__tamano == self.__capacidad

    def insertar(self, x):
        if self.llena():
            print("La cola está llena, no se puede insertar más elementos")
            
        self.__final = (self.__final + 1) % self.__capacidad #calcula la nueva posicion del final de la cola
        self.__dato[self.__final] = x                        # inserta el nuevo elemento en el final
        self.__tamano += 1                                   #incrementa tamaño de cola
        
        
    def suprimir(self):
        if self.vacia():
            print("La cola está vacía, no se puede suprimir")
        elemento = self.__dato[self.__cabeza]                      #guarda en elemento el valor de la cabeza (10)
        self.__cabeza = (self.__cabeza + 1) % self.__capacidad     # actualiza la nueva cabeza
        self.__tamano -= 1                                          #decrementa la cola
        print("elemento suprimido ",elemento)
    
    def recorrer(self):
        if self.vacia():
            print("La cola está vacía")
        print("Elementos en la cola:")
        indice = self.__cabeza                       #guarda el indice de la cabeza
        for i in range(self.__tamano):               #recorre la cola
            print(self.__dato[indice])               #muestra cada dato
            indice = (indice + 1) % self.__capacidad  #actualiza el indice para que apunte al sig elemento
        print()

    def crear(self): #puede ser utilizado para reinicializar la cola en cualquier momento, limpiando todos los elementos que había y volviendo a un estado inicial, como si fuera una nueva cola.
        self.__dato = np.empty(self.__capacidad, dtype=int)
        self.__cabeza = 0
        self.__final = -1
        self.__tamano = 0
        print("Cola creada/inicializada")

    #capacida dato cabeza final __tamano

    def i (self, x):
        if self.llena():
            print("cola llena")
        else:
            self.__final= (self.__final + 1) % self.__capacidad
            self.__dato[self.__final]= x
            self.__tamano +=1
    
    def s(self):
        if self.vacia():
            print("lista vacia")
        else: 
            x = self.__dato[self.__cabeza]
            self.__cabeza = (self.__cabeza + 1) % self.__capacidad
            self.__tamano -= 1
            print("elemento suprimido",x)






# Ejemplo de uso
if __name__ == '__main__':
    cola = ColaSecuencialNP(5)
    
    # Crear la cola
    cola.crear()
    
    # Insertar elementos
    cola.insertar(10)
    cola.insertar(20)
    cola.insertar(30)
    
    # Recorrer la cola
    cola.recorrer()
    
    # Suprimir un elemento
    cola.s()
    
    # Recorrer después de la supresión
    cola.recorrer()
    
    # Insertar más elementos
    cola.insertar(40)
    cola.insertar(50)
    
  
    # Recorrer la cola
    cola.recorrer()
    
    # Verificar si está llena
    print("¿La cola está llena?", cola.llena())
