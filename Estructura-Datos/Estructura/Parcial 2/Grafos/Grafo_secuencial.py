class grafoSecuecnial:
    def __init__(self, numero_vertices) -> None:
        self.numero_vertices = numero_vertices
        self.matriz_adyacencia = [[0] * numero_vertices for _ in range(self.numero_vertices)]
        # T(n) = n^2 -> O(n^2)
    def aristas(self,u,v):
        self.matriz_adyacencia[u][v] = 1
        self.matriz_adyacencia[v][u] = 1
        # T(n) = 1 -> O(1)      
    def mostrar(self):
        for i in self.matriz_adyacencia:
            print(i)
        # T(n) = n^2 -> O(n^2)       
    def adyacente(self, u):
        for v in range(self.numero_vertices):
            if self.matriz_adyacencia[u][v] == 1:
                print(v)
        return
        # Coste (peor caso): revisar fila -> T(n) = n -> O(n)
    def encontrar_camino(self, u, v, visitados=None, camino=None):
        if visitados is None:
            visitados = [False] * self.numero_vertices  # Inicializar los nodos visitados
        if camino is None:
            camino = []  # Inicializar el camino
        # Marcar el nodo actual como visitado y agregarlo al camino
        visitados[u] = True
        camino.append(u)
        # Si llegamos al nodo destino, devolvemos el camino actual
        if u == v:
            return camino
        # Explorar los vecinos del nodo actual
        for vecino in range(self.numero_vertices):
            if self.matriz_adyacencia[u][vecino] == 1 and not visitados[vecino]:
                resultado = self.encontrar_camino(vecino, v, visitados, camino)
                if resultado:
                    return resultado
        # T(n) = n^2 -> O(n^2)
    
    def conexo(self):
        bandera = False
        contador = 0
        for i in range(self.numero_vertices):
            for j in range(self.numero_vertices):
                if self.matriz_adyacencia[i][j] == 1:
                    bandera = True
                    if bandera:
                        contador += 1
                        break
        if contador == self.numero_vertices:
            return True
        else:
            return False
        # Coste (peor caso): doble bucle sobre matriz -> T(n) = n^2 -> O(n^2)       
    def bea(self, inicio):
        visitados = [False] * self.numero_vertices
        cola = [inicio]
        visitados[inicio] = True
        while cola:
            nodo = cola.pop(0)  # Extraer el primer nodo de la cola
            print(nodo, end=" ")  # Procesar el nodo
            # Agregar los vecinos no visitados a la cola
            for vecino in range(self.numero_vertices):
                if self.matriz_adyacencia[nodo][vecino] == 1 and not visitados[vecino]:
                    cola.append(vecino)
                    visitados[vecino] = True
                else:
                    print("Ya se visitaron todos los vecinos del nodo, ahora a volver a iterar")
        return
        # Coste (peor caso, matriz): por cada vértice se comprueban n vecinos -> T(n) = n^2 -> O(n^2)
                    
    def bep(self, inicio):
        visitados = [False] * self.numero_vertices
        pila = [inicio]

        while pila:
            nodo = pila.pop()
            if not visitados[nodo]:
                print(nodo, end=" ")
                visitados[nodo] = True

            for vecino in range(self.numero_vertices - 1, -1, -1):
                if self.matriz_adyacencia[nodo][vecino] == 1 and not visitados[vecino]:
                    pila.append(vecino)

        # Coste (peor caso, matriz): DFS con matriz -> T(n) = n^2 -> O(n^2)
                        
if __name__ == "__main__":
    grafo = grafoSecuecnial(3)
    grafo.aristas(0,1)
    grafo.aristas(1,2)
    grafo.mostrar()
    
    grafo.conexo()
    