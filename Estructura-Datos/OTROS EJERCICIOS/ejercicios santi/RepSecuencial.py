import numpy as np

class Lista:
    def __init__(self, cantidad=3):
        self.__Elementos = np.empty(cantidad, dtype=int)
        self.__ult = -1
        self.__tamanio=cantidad
        
    def insertar(self, x, p):
        if p-1 < 0 or p-1 > self.__ult+1:
            print('Posicion Invalida')
            return  
        if self.__ult+1 == self.__tamanio:
            nuevo_tamanio = self.__tamanio * 2
            self.__Elementos.resize(nuevo_tamanio)
            self.__tamanio = nuevo_tamanio
        if(self.__ult==-1):
            self.__ult+=1
            self.__Elementos[self.__ult]=x
            return
        else:
            for i in range(self.__ult, p - 1, -1):
                self.__Elementos[i] = self.__Elementos[i-1]
            self.__Elementos[p - 1] = x
        self.__ult += 1

    def suprimir(self, p):
        if p-1 < 0 or p-1 > self.__ult:
            print('Posicion Invalida')
            return        
        for i in range(p - 1, self.__ult):
            self.__Elementos[i] = self.__Elementos[i+1]     
        self.__Elementos[self.__ult] = 0  
        self.__ult -= 1 
    
    def Recuperar(self, p):
        if p-1 < 0 or p-1 > self.__ult:
            print('Posicion Invalida')
            return        
        x=self.__Elementos[p-1]
        for i in range(p - 1, self.__ult):
            self.__Elementos[i] = self.__Elementos[i + 1]      
        self.__Elementos[self.__ult] = 0 
        self.__ult -= 1
        return  x
    
    def Buscar(self,x):
        encontrado=False
        i=0
        while(i<len(self.__Elementos)):
            if(self.__Elementos[i]==x):
                encontrado=True
                i=len(self.__Elementos)
            i+=1
        if(encontrado==True):
            print('Encontrado')
        else:
            print('No Encontrado')
    
    def Vacia(self):
        if(self.__ult==-1):
            print('Lista VAcia')
            return(True)
        else:
            print('Lista con elementos')
            return(False)

    def Recorrer(self):
        for i in range(0, self.__ult+1):
            print(self.__Elementos[i])

    def Siguiente(self,p):
        if not self.Vacia() and 0<=p-1 and p-1<self.__ult:
            x=self.__Elementos[p]
            return(x)
    def Anterior(self,p):
        if not self.Vacia() and 0<p-1 and p-1<=self.__ult:
            x=self.__Elementos[p-2]
            return(x)
            
    def Primero(self):      
        print(self.__Elementos[0])
    
    def Ultimo(self):      
        print(self.__Elementos[self.__ult])
    






