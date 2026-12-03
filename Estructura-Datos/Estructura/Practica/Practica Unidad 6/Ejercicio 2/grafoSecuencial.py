from collections import deque
class GrafoSecuencial:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.matriz_adyacencia = [[0] * num_vertices for _ in range(num_vertices)]
    
    def agregar_arista(self, origen, destino):
        self.matriz_adyacencia[origen][destino] = 1
    
    def eliminar_arista(self, origen, destino):
        self.matriz_adyacencia[origen][destino] = 0

    def existe_arista(self, origen, destino):
        return self.matriz_adyacencia[origen][destino] == 1
    
    def obtener_vecinos(self, vertice): #adyacencia
        vecinos = []
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[vertice][i] == 1:
                vecinos.append(i)
        return vecinos

    # Método para buscar un camino usando DFS
    def camino(self, u, v):
        visitados = [False] * self.num_vertices
        camino = []

        # Función auxiliar DFS
        def dfs(actual, destino):
            if actual == destino:
                return True
            visitados[actual] = True
            for vecino in range(self.num_vertices):
                if self.matriz_adyacencia[actual][vecino] == 1 and not visitados[vecino]:
                    camino.append(vecino)
                    if dfs(vecino, destino):
                        return True
                    camino.pop()  # Si no encontramos el camino, retrocedemos
            return False

        # Iniciamos la búsqueda
        camino.append(u)
        if dfs(u, v):
            return camino
        else:
            return "No existe camino de {} a {}".format(u, v)
    
    def conexo(self):
        # Usamos DFS para verificar la conectividad
        visitados = [False] * self.num_vertices

        def dfs(v):
            visitados[v] = True
            for i in range(self.num_vertices):
                if self.matriz_adyacencia[v][i] == 1 and not visitados[i]:
                    dfs(i)

        dfs(0)  # Empezamos desde el primer nodo
        return all(visitados)  # Si todos los nodos fueron visitados, el grafo es conexo
    
    
    def aciclico(self):
        # Utilizamos DFS para detectar ciclos
        visitados = [False] * self.num_vertices
        pila_recursion = [False] * self.num_vertices

        def dfs(v):
            visitados[v] = True
            pila_recursion[v] = True

            for i in range(self.num_vertices):
                if self.matriz_adyacencia[v][i] == 1:
                    if not visitados[i]:
                        if dfs(i):
                            return True
                    elif pila_recursion[i]:
                        return True

            pila_recursion[v] = False  # Al terminar con el nodo, lo sacamos de la pila de recursión
            return False

        # Ejecutamos DFS para cada nodo no visitado
        for nodo in range(self.num_vertices):
            if not visitados[nodo]:
                if dfs(nodo):
                    print("El grafo no es acíclico, tiene un ciclo.")
                    return# Salimos de la función si encontramos un ciclo

        print("No se encontró ningún ciclo, el grafo es acíclico.")


    def Rea(self, inicio):  # en anchura
        visitados = [False] * self.num_vertices   # crea la lista con vertices en falso
        cola = deque([inicio])    # inicia una cola con el vertice inicio
        visitados[inicio] = True  # si lo visita lo pone en True
        resultado = []  # crea una lista para almacenar los vertices visitados

        while cola:
            v = cola.popleft() #extrae el primer elemento de la cola
            resultado.append(v) # lo agrega a la lista

            for i in range(self.num_vertices):  #recorre
                if self.matriz_adyacencia[v][i] == 1 and not visitados[i]: # si existe una arista entre v a i, y todavia no fue visitado
                    cola.append(i)   #lo agrega a la cola
                    visitados[i] = True # lo pone en verdadero,
        return resultado 
    
    def Rep(self, inicio): # en profundidad
        visitados = [False] * self.num_vertices  #crea una lista con valor falso para cada vertice indicando que ninguno fue visitado
        resultado = []  #almacena el orden de los vertices visitados

        def dfs(v):
            visitados[v] = True  #marca que el vertice se visito
            resultado.append(v)  # lo agrega a la lista de orden
            for i in range(self.num_vertices):  #recorre los vertices
                if self.matriz_adyacencia[v][i] == 1 and not visitados[i]:  # revisa cada vertice, si existe una arista de v a i y i no ha sido visitado aun, 
                    dfs(i)                                                  # entonces llama recursivamente a dfs(i) para continuar el recoorido de ese vertice

        dfs(inicio)
        return resultado 

    def mostrar(self):
        for fila in self.matriz_adyacencia:
            print(fila)

# Crear un grafo de 3 vértices
grafo = GrafoSecuencial(4)

# Agregar algunas aristas
grafo.agregar_arista(0, 1)
grafo.agregar_arista(0, 2)
grafo.agregar_arista(2, 0)
grafo.agregar_arista(2, 3)
grafo.agregar_arista(3, 2)
grafo.agregar_arista(1, 0)
grafo.agregar_arista(1, 3)
grafo.agregar_arista(3, 1)
# grafo.eliminar_arista(0, 1)
grafo.mostrar()
print("\n")
print(grafo.existe_arista(0, 0))
print(grafo.obtener_vecinos(0))


print(grafo.camino(0, 2)) # [0,1,2]
print(grafo.conexo()) # True

print(grafo.aciclico()) # el grafo no es aciclico

print(grafo.Rea(0))
print(grafo.Rep(0))