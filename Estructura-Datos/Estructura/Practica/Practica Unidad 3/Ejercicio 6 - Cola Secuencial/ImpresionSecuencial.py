class colaSecuencial:
    def __init__(self, capacidad):
        self.__capacidad = capacidad
        self.__dato = [None] * self.__capacidad
        self.__cabeza = 0
        self.__final = 0
        self.__tamanio = 0
        
    def vacio(self):
        return self.__capacidad == 0
    
    def insertar(self,x):
        if self.__tamanio == self.__capacidad:
            raise Exception('La cola esta llena')
        self.__dato[self.__final] = x
        self.__final = (self.__final + 1 ) % self.__capacidad
        self.__tamanio =+ 1
        
    def suprimir(self):
        if self.vacio():
            raise Exception ('La cola esta llena')
        x = self.__dato[self.__cabeza]
        self.__cabeza = (self.__cabeza + 1) % self.__capacidad
        self.__tamanio -= 1
        return x

                
                