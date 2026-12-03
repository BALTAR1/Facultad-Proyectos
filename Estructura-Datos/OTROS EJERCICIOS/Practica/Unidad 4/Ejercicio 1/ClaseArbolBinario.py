from graphviz import Digraph

from ArbolBinarioNodo import Nodo
class ArbolBinario:
    __raiz: object
    __altura: int

    def __init__(self):
        self.__raiz = None
        self.__altura = 0
        
    def insertarRaiz(self,dato):
        nuevo = Nodo(dato)
        if self.__raiz is None:
            self.__raiz = nuevo
            self.__altura = 1
        else:
            self.insertar(nuevo,self.__raiz)
        
    def insertar(self,nuevo,raiz):
        alturaIzquierda=1
        alturaDerecha=1
        if nuevo.getDato() < raiz.getDato():
            if raiz.getIzquierda() is None:
                raiz.setIzquierda(nuevo)
                alturaIzquierda+=1
            else:
                self.insertar(nuevo,raiz.getIzquierda())
        elif nuevo.getDato() > raiz.getDato():
            if raiz.getDerecha() is None:
                raiz.setDerecha(nuevo)
                alturaDerecha+=1
            else:
                self.insertar(nuevo,raiz.getDerecha())
        elif nuevo.getDato() == raiz.getDato():
            print("El dato ya existe")
        self.__altura = max(alturaIzquierda,alturaDerecha)        
            
    def suprimir(self, dato):
        self.__raiz = self.__suprimir(self.__raiz, dato)

    def __suprimir(self, nodo, dato):
        if nodo is None:
            return nodo

        if dato < nodo.getDato():
            nodo.setIzquierda(self.__suprimir(nodo.getIzquierda(), dato))
        elif dato > nodo.getDato():
            nodo.setDerecha(self.__suprimir(nodo.getDerecha(), dato))
        else:
            if nodo.getIzquierda() is None and nodo.getDerecha() is None:
                nodo = None
            elif nodo.getIzquierda() is None:
                nodo = nodo.getDerecha()
            elif nodo.getDerecha() is None:
                nodo = nodo.getIzquierda()
            else:
                sucesor = self.__minValueNode(nodo.getDerecha())
                nodo.setDato(sucesor.getDato())
                nodo.setDerecha(self.__suprimir(nodo.getDerecha(), sucesor.getDato()))

        return nodo
    
    def __minValueNode(self,nodo):
        actual = nodo
        while actual.getIzquierda() is not None:
            actual = actual.getIzquierda()
        return actual
    
    def buscar(self,dato):
        return self.buscarDato(self.__raiz,dato)    

    def buscarDato(self, nodo, dato):
        if nodo is None:
            return None
        if nodo.getDato() == dato:
            print("El dato existe")
            return nodo.getDato()
        elif dato < nodo.getDato():
            return self.buscar(nodo.getIzquierda(), dato)
        else:
            return self.buscar(nodo.getDerecha(), dato)
            
    def nivel(self,dato):
        nivel=0
        actual = self.__raiz
        while actual is not None:
            if dato == actual.getDato():
                return nivel
            elif dato < actual.getDato():
                actual = actual.getIzquierda()
                nivel+=1
            elif dato > actual.getDato():
                actual = actual.getDerecha()
                nivel+=1
            else:
                return print("Error: el dato no existe")
    
    def hoja(self,dato):
        actual = self.__raiz
        nodo = self.buscar(dato)
        if nodo is not None:
            if nodo.getIzquierda() is None and nodo.getDerecha() is None:
                return True
            else:
                return False
        else:
            return False
                
        
        
    def hijo(self,padre,hijo):
        actual = self.__raiz
        nodo = self.buscar(padre)
        if nodo is not None:
            if nodo.getIzquierda() == hijo or nodo.getDerecha() == hijo:
                return True
            else:
                return False
        else:
            return False
    
    def padre(self,padre,hijo):
        actual = self.__raiz
        nodo = self.buscar(padre)
        if nodo is not None:
            if nodo.getIzquierda() == hijo or nodo.getDerecha() == hijo:
                return True
            else:
                return False
        else:
            return False
        

    def camino(self, inicio, final):
        nodoInicio = self.buscar(inicio)
        
        if nodoInicio is None:
            return None  
        camino = [] 
        def encontrarCamino(nodo, final):
            if nodo is None:
                return False
            camino.append(nodo.getDato())
            if nodo.getDato() == final:
                return True
            if encontrarCamino(nodo.getIzquierda(), final):
                return True
            if encontrarCamino(nodo.getDerecha(), final):
                return True
            camino.pop()
            return False
        if encontrarCamino(nodoInicio, final):
            return camino
        else:
            return None
        
    def altura(self):
        return self.__altura
    
    def preorden(self):
        resultado = []
        if self.__raiz is not None:
            self.__preorden(self.__raiz,resultado)
        return resultado
            
    def __preorden(self,nodo,resultado):
        if nodo is not None:
            resultado.append(nodo.getDato())
            self.__preorden(nodo.getIzquierda(),resultado)
            self.__preorden(nodo.getDerecha(),resultado)
    
    def inorden(self):
        resultado = []
        if self.__raiz is not None:
            self.__inorden(self.__raiz,resultado)
        return resultado
    
    def __inorden(self,nodo,resultado):
        if nodo is not None:
            self.__inorden(nodo.getIzquierda(),resultado)
            resultado.append(nodo.getDato())
            self.__inorden(nodo.getDerecha(),resultado)
    
    def postorden(self):
        resultado = []
        if self.__raiz is not None:
            self.__postorden(self.__raiz,resultado)
        return resultado
    
    def __postorden(self,nodo,resultado):
        if nodo is not None:
            self.__postorden(nodo.getIzquierda(),resultado)
            self.__postorden(nodo.getDerecha(),resultado)
            resultado.append(nodo.getDato())
    
    
if __name__ == "__main__":
    arbol = ArbolBinario()
    arbol.insertarRaiz(10)
    arbol.insertarRaiz(5)
    arbol.insertarRaiz(20)
    arbol.insertarRaiz(3)
    arbol.insertarRaiz(7)
    arbol.insertarRaiz(12)
    arbol.insertarRaiz(18)
    resultado= arbol.preorden()
    print("Recorrido en preorden:", resultado)
    arbol.suprimir(10)
    resultado2 = arbol.preorden()
    print("Recorrido en preorden:", resultado2)
