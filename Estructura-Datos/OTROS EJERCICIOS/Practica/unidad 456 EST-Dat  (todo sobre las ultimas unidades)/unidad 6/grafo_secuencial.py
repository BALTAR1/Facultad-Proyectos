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
    
    def obtener_vecinos(self, vertice):
        vecinos = []
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[vertice][i] == 1:
                vecinos.append(i)
        return vecinos

    def imprimir_grafo(self):
        for fila in self.matriz_adyacencia:
            print(fila)
 # Crear un grafo de 3 vértices
grafo = GrafoSecuencial(3)

# Agregar algunas aristas
grafo.agregar_arista(0, 1)
grafo.agregar_arista(1, 2)
grafo.agregar_arista(0, 2)
#grafo.eliminar_arista(0,1)
print(grafo.existe_arista(0,0))
print(grafo.obtener_vecinos(0))
# Imprimir el grafo
grafo.imprimir_grafo()
