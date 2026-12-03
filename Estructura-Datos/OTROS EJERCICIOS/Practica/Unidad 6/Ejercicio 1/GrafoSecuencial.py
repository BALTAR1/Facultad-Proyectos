import numpy as np

class GrafoSecuencial:
    __nodo: np.ndarray
    __tamano: int
    
    def __init__(self, tamano):
        self.__nodo = np.zeros((tamano, tamano), dtype=int)
        self.__tamano = tamano
        
    def insertar(self, nodo1, nodo2):
        if 0 <= nodo1 < self.__tamano and 0<= nodo2 < self.__tamano:
            self.__nodo[nodo1, nodo2] = 1
            self.__nodo[nodo2, nodo1] = 1
            
    def adyacentes(self,nodo):
        if 0 <= nodo < self.__tamano:
            adyacentes = []
            for i in range(self.__tamano):
                if self.__nodo[nodo,i] == 1:
                    adyacentes.append(i)
            return adyacentes
        
    def camino(self,nodoInicio, nodoFinal):
        if 0 <= nodoInicio < self.__tamano and 0<= nodoFinal < self.__tamano:
            visitados = set()
            caminoRecorrido = []
            if self.hallarCamino(nodoInicio,nodoFinal,visitados,caminoRecorrido):
                return caminoRecorrido
            else:
                raise ValueError(f"No existe camino desde {nodoInicio} a {nodoFinal}")
        else:
            raise ValueError("Nodos fuera de rango")
        
    def hallarCamino(self, nodoActual, nodoFinal, visitados, caminoRecorrido):
        visitados.add(nodoActual)
        caminoRecorrido.append(nodoActual)
        if nodoActual == nodoFinal:
            return True
        else:
            for adyacente in self.adyacentes(nodoActual):
                if adyacente not in visitados:
                    if self.hallarCamino(adyacente, nodoFinal, visitados, caminoRecorrido):
                        return True
        caminoRecorrido.pop()
        return False
    
    def esConexo(self):
        visitados = set()
        self.buscarConexos(0, visitados)
        if len(visitados) == self.__tamano:
            return True
        else:
            return False

    def buscarConexos(self, nodo, visitados):
        visitados.add(nodo)
        for adyacente in self.adyacentes(nodo):
            if adyacente not in visitados:
                self.buscarConexos(adyacente, visitados)
    
    
    
    def mostrarMatriz(self):
        print(self.__nodo)



if __name__ == ('__main__'):
    grafo = GrafoSecuencial(5)  
    grafo.insertar(0, 1)
    grafo.insertar(0, 2)
    grafo.insertar(1, 2)
    grafo.insertar(1, 3)
    grafo.insertar(3, 4)
    if grafo.esConexo():
        print("El grafo es conexo")
    else:
        print("El grafo no es conexo")

    try:
        camino = grafo.camino(0, 2)
        print(f"Camino de 0 a 2: {camino}")
    except ValueError as e:
        print(e)

    try:
        camino = grafo.camino(0, 4)
        print(f"Camino de 0 a 4: {camino}")
    except ValueError as e:
        print(e) 
        
        