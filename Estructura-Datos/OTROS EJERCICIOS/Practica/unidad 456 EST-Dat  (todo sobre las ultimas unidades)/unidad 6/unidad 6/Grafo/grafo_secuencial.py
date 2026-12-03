from collections import deque
class GrafoSecuencial:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.matriz_adyacencia = [[0] * num_vertices for _ in range(num_vertices)]
    
    def agregar_arista(self, origen, destino):
        self.matriz_adyacencia[origen][destino] = 1
        self.matriz_adyacencia[destino][origen] = 1  # Para que sea no dirigido, también agregamos la arista inversa
    
    def eliminar_arista(self, origen, destino):
        self.matriz_adyacencia[origen][destino] = 0
        self.matriz_adyacencia[destino][origen] = 0  # Eliminamos también la arista inversa

    def existe_arista(self, origen, destino):
        return self.matriz_adyacencia[origen][destino] == 1
    
    def obtener_vecinos(self, vertice):
        vecinos = []
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[vertice][i] == 1:
                vecinos.append(i)
        return vecinos

    def camino(self, u, v):
        visitados = [False] * self.num_vertices
        camino = []

        def dfs(actual, destino):
            if actual == destino:
                return True
            visitados[actual] = True
            for vecino in range(self.num_vertices):
                if self.matriz_adyacencia[actual][vecino] == 1 and not visitados[vecino]:
                    camino.append(vecino)
                    if dfs(vecino, destino):
                        return True
                    camino.pop()
            return False

        camino.append(u)
        if dfs(u, v):
            return camino
        else:
            return "No existe camino de {} a {}".format(u, v)
    
    def conexo(self):
        visitados = [False] * self.num_vertices

        def dfs(v):
            visitados[v] = True
            for i in range(self.num_vertices):
                if self.matriz_adyacencia[v][i] == 1 and not visitados[i]:
                    dfs(i)

        dfs(0)
        return all(visitados)
    
    def aciclico(self):
        visitados = [False] * self.num_vertices
        pila_recursion = [False] * self.num_vertices

        def dfs(v, padre):
            visitados[v] = True
            for i in range(self.num_vertices):
                if self.matriz_adyacencia[v][i] == 1:
                    if not visitados[i]:
                        if dfs(i, v):
                            return True
                    elif i != padre: # Si encontramos un vértice ya visitado y no es el padre, entonces es un ciclo
                        return True
            return False

        for nodo in range(self.num_vertices):
            if not visitados[nodo]:
                if dfs(nodo, -1):
                    print("El grafo no es acíclico, tiene un ciclo.")
                    return
        print("No se encontró ningún ciclo, el grafo es acíclico.")

    def Rea(self, inicio):
        visitados = [False] * self.num_vertices
        cola = deque([inicio])
        visitados[inicio] = True
        resultado = []

        while cola:
            v = cola.popleft()
            resultado.append(v)

            for i in range(self.num_vertices):
                if self.matriz_adyacencia[v][i] == 1 and not visitados[i]:
                    cola.append(i)
                    visitados[i] = True
        return resultado 
    
    def Rep(self, inicio):
        visitados = [False] * self.num_vertices
        resultado = []

        def dfs(v):
            visitados[v] = True
            resultado.append(v)
            for i in range(self.num_vertices):
                if self.matriz_adyacencia[v][i] == 1 and not visitados[i]:
                    dfs(i)

        dfs(inicio)
        return resultado 

    def mostrar(self):
        for fila in self.matriz_adyacencia:
            print(fila)

# Crear un grafo de 4 vértices
grafo = GrafoSecuencial(4)

# Agregar algunas aristas
grafo.agregar_arista(0, 1)
grafo.agregar_arista(0, 2)
grafo.agregar_arista(2, 3)
grafo.agregar_arista(1, 3)
#grafo.eliminar_arista(0,1)
# Mostrar la matriz de adyacencia
grafo.mostrar()
print("\n")

# Verificar existencia de arista
print(grafo.existe_arista(0, 1))

# Obtener vecinos
print(grafo.obtener_vecinos(0))

# Buscar camino entre vértices
print(grafo.camino(0, 3))

# Verificar si el grafo es conexo
print(grafo.conexo())

# Verificar si el grafo es acíclico
print(grafo.aciclico())

# Recorridos en anchura y profundidad
print(grafo.Rea(0))
print(grafo.Rep(0))
