class listaSecuencial: 
    __datos : None
    __tope : int 
    __tamaño : int 

    def __init__(self,tope =0,tamaño=100):
        self.__datos = [None]*tamaño  # Aquí está el "arreglo" (array) de la lista
        self.__tope = tope
        self.__tamaño = tamaño

    def vacia(self):
        return self.__tope == 0
    
    def llena(self):
        return self.__tope == self.__tamaño
    
    def insertar_elemento(self,elemento):
        if self.llena():
            print("Lista llena")
            return False
           # Buscar la posición donde insertar (orden ascendente)
        i = 0 
        while i < self.__tope and self.__datos[i] < elemento:
            i += 1
           # Desplazar a la derecha para hacer lugar
        for j in range(self.__tope, i, -1):
            self.__datos[j] = self.__datos[j-1]
           # Insertar el nuevo elemento(Fuera del for)
        self.__datos[i] = elemento
        self.__tope += 1
        return True
    
    def mostrar(self):
        print("Lista:",[self.__datos[i] for i in range(self.__tope)])

    # Si nos hubieran pedido una lista enlazada , usariamos nodos donde declaramos dato , siguiente 
    # Y hacemos un metodo getDato , getSiguiente y setSiguiente(self.__siguiente = siguiente)