from collections import deque

class GrafoSecuencial:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.matriz_adyacencia = [[0] * num_vertices for _ in range(num_vertices)]

    def agregar_arista(self, origen, destino):
        self.matriz_adyacencia[origen][destino] = 1
        self.matriz_adyacencia[destino][origen] = 1

    def obtener_vecinos(self, vertice):
        vecinos = []
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[vertice][i] == 1:
                vecinos.append(i)
        return vecinos

    def mostrar(self):
        # Mostramos la matriz de adyacencia para visualizar las conexiones entre nodos
        for fila in self.matriz_adyacencia:
            print(fila)

    def camino(self, u, v):
        visitados = [False] * self.num_vertices# Creamos una lista para marcar los nodos visitados, inicializados como no visitados
        pila = [(u, [u])] # Inicializamos la pila con el nodo inicial 0 y un camino que contiene solo ese nodo 0
        while pila:# Mientras haya elementos en la pila
            actual, camino = pila.pop() # Sacamos el último elemento agregado en la pila (LIFO)
            if actual == v:# Verificamos si hemos llegado al nodo destino
                return camino  # Si llegamos, devolvemos el camino encontrado
            visitados[actual] = True  # Marcamos el nodo actual como visitado
            for vecino in self.obtener_vecinos(actual):  # Iteramos sobre los vecinos del nodo actual
                if not visitados[vecino]:  # Si el vecino no ha sido visitado
                    pila.append((vecino, camino + [vecino])) # Agregamos el vecino a la pila con el camino actualizado
        # Si no se encuentra el camino, devolvemos un mensaje
        print(f"No existe camino de {u} a {v}")
    
if __name__ == '__main__':
    # Creamos un grafo con 4 nodos
    grafo = GrafoSecuencial(4)
    grafo.agregar_arista(0, 2)
    grafo.agregar_arista(0, 1)
    grafo.agregar_arista(1, 3)
    print(grafo.obtener_vecinos(1))
    u = int(input("Ingrese nodo inicial: "))
    v = int(input("Ingrese nodo final: "))
    print("Camino:", grafo.camino(u, v))
    grafo.mostrar()
