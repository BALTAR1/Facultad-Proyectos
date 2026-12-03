import numpy as np

class listaSecuencial:
    __items = None
    __tamanio = int
    
    def __init__(self, tamanio_inicial = 10):
        self.__items = np.empty(tamanio_inicial, dtype=object)
        self.__tamanio = 0
        
    def insertar(self, x, p):
        if 1 <= p <= self.__tamanio + 1:
            if self.__tamanio == 0: 
                self.__items[0] = x
            else: 
                self.__items[p:self.__tamanio + 1] = self.__items[p-1:self.__tamanio]
                self.__items[p-1] = x
            self.__tamanio += 1
        else:
            raise IndexError('Indice fuera del rango')
        
    def suprimir(self, p):
        if 1 <= p <= self.__tamanio:
            #La funcionalidad de los : es seleccionar un rango de los elementos en los arreglos
            self.__items[p-1:self.__tamanio-1] = self.__items[p: self.__tamanio]
            self.__tamanio -= 1
        else:
            raise IndexError('Indice fuera del rango')
        
    def recuperar(self, p):
        if 1 <= p <= self.__tamanio:
            return print('Elemento recuperado: ', self.__items[p-1])
        else:
            raise IndexError('Indice fuera de rango')
        
    def mostrar(self):
        print('Lista: ',self.__items[:self.__tamanio])
        
    def primer_elemento(self):
        if self.__tamanio > 0:
            return self.__items[0]
        else:
            raise IndexError('Indice fuera del rango')
        
    def ultimo_elemento(self):
        if self.__tamanio > 0:
            return self.__items[self.__tamanio - 1]
        else:
            raise IndexError('Indice fuera del rango')

    def buscar_elemento(self, x):
        i = 0
        while i < len(self.__items) and self.__items[i] != x:
            i += 1
            if self.__items[i] == x:
                print('Elemento encontrado')
                p = i
        return p
        
    def mostrar_indices(self):
        i = 0
        while i < len(self.__items):
            print('Indice: ',i)
            i += 1
        
    
if __name__ == '__main__':
    lista = listaSecuencial()
    lista.insertar(10,1)
    lista.insertar(20,2)
    lista.insertar(15,3)
    lista.insertar(80,4)
    
    print('La lista de elementos es: ')
    lista.mostrar()
    
    #Vamos a eliminar el elemento de la posicion 2
    lista.suprimir(2)
    print('Lista actualizada con el elemento 20 eliminado')
    lista.mostrar()
    
    #Vamos a recuperar el elemento 15, en este caso el 15 esta en la posicion 2 ya que anteriormente eliminamos
    #un elementos
    lista.recuperar(2)
    
    #Vamos a ver cual es el primer elemento de la lista
    print('El primer elemento de la lista es: ', lista.primer_elemento())
    
    #Vamos a ver cual es el ultimo elemento de la lista
    print('El utlimo elemento de la lista es: ',lista.ultimo_elemento())
    
    print('La posicion del elemento es: ',lista.buscar_elemento(15))
    
    lista.mostrar_indices()
    
    lista.mostrar()