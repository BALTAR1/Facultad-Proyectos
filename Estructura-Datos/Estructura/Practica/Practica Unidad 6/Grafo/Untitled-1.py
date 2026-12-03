class Grafo_Secuencial:
    __tamaño = int
    def __init__(self, tamaño) -> None:
        self.__tamaño = tamaño
        self.matriz_adyacencia = [[] * self.__tamaño for _ in range(self.__tamaño)] #creamos la matriz

    def insertar(self,u,v):
        self.matriz_adyacencia[u][v] = 1
        self.matriz_adyacencia[v][u] = 1

    def nodo_adyacente(self,u): #metodo para ver los nodos adyacentes de u
        for v in range(self.__tamaño):
            if self.matriz_adyacencia[u][v] == 1:
                return v
            else:
                print("No hay nodos adyacentes")

    def conexo(self): #metodo para verificar si todos los nodos estan conectados
        contador = 0
        bandera = False
        for u in range(self.__tamaño):
            for v in range(self.__tamaño):
                if self.matriz_adyacencia[u][v] == 1:
                    bandera = True
                    if bandera:
                        contador += 1
                        break
        if contador == self.__tamaño:
            print("El grafo es conexo")
        else:
            print("El grafo es disconexo")

    def camino(self,inicio,destino):
        camino = []
        nodos_visitado = [False] * self.__tamaño

        nodos_visitado[inicio] = True
        camino.append(inicio)

        if inicio == destino:
            return camino
        
        for vecino in range(self.__tamaño):
            if self.matriz_adyacencia[inicio][vecino] == 1 and not nodos_visitado[vecino]:
                resultado = self.camino(vecino,destino)
                if resultado:
                    return resultado
    
    def bea(self,inicio):
        cola = [inicio]
        visitados = [None] * self.__tamaño
        visitados[inicio] = True

        while cola:
            nodo = cola.pop(0)
            print(nodo, end= "")
            for vecinos in range(self.__tamaño):
                if self.matriz_adyacencia[inicio][vecinos] == 1 and not visitados[vecinos]:
                    cola.append(vecinos)
                    visitados[vecinos] = True
        return
    
    def bep(self,inicio):
        pila = [inicio]
        visitado = [None] * self.__tamaño
        visitado[inicio] = True

        while pila:
            nodo = pila.pop()
            print(nodo,end="")
            for vecinos in range(self.__tamaño -1, -1, -1):
                if self.matriz_adyacencia[nodo][vecinos] == 1 and not visitado[vecinos]:
                    pila.append(vecinos)
        return

            



                

        