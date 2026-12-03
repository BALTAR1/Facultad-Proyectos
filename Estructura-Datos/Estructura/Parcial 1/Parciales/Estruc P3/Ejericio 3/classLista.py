class ListaEnlazada:
    __dato : object
    __capacidad : int 

    def __init__(self,capacidad = 100):
        self.__dato = []
        self.__capacidad = capacidad
    
    def insertar(self,elemento):
        if len(self.__dato) < self.__capacidad:
            self.__dato.append(elemento)
        else:
            print("Lista llena")
        
    def buscar(self,elemento):
        for i in range(len(self.__dato)):
            if self.__dato[i] == elemento:
                return i 
        return -1 # No se encontró el elemento
    
    def mostrar(self):
        print(self.__dato)