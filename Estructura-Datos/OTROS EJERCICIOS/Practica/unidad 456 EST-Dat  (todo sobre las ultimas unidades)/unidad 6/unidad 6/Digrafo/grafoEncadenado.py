from collections import deque
class GrafoEncadenado:
    def __init__(self):
        self.lista_adyacencia = {}

    def agregar_vertice(self, vertice):
        if vertice not in self.lista_adyacencia:
            self.lista_adyacencia[vertice] = []

    def agregar_arista(self, origen, destino):
        if origen in self.lista_adyacencia and destino not in self.lista_adyacencia[origen]:
            self.lista_adyacencia[origen].append(destino)

    def eliminar_arista(self, origen, destino):
        if origen in self.lista_adyacencia and destino in self.lista_adyacencia[origen]:
            self.lista_adyacencia[origen].remove(destino)

    def obtener_vecinos(self, vertice):
        return self.lista_adyacencia.get(vertice, [])

    def imprimir_grafo(self):
        for vertice, vecinos in self.lista_adyacencia.items():
            print(f'{vertice}: {vecinos}')

    # Método para buscar un camino usando DFS
    def camino(self, u, v):
        visitados = set()  # usamos un conjunto para vértices visitados
        camino = []

        def dfs(actual):
            if actual == v:
                return True
            visitados.add(actual)
            for vecino in self.obtener_vecinos(actual):
                if vecino not in visitados:
                    camino.append(vecino)
                    if dfs(vecino):
                        return True
                    camino.pop()
            return False

        camino.append(u)
        if dfs(u):
            return camino
        else:
            return f"No existe camino de {u} a {v}"

    # Verificar si el grafo es conexo usando DFS
    def conexo(self):
        visitados = set()

        def dfs(v):
            visitados.add(v)
            for vecino in self.obtener_vecinos(v):
                if vecino not in visitados:
                    dfs(vecino)

        vertices = list(self.lista_adyacencia.keys())
        if not vertices:
            return True  # Grafo vacío, lo consideramos conexo

        dfs(vertices[0])
        return len(visitados) == len(self.lista_adyacencia)

    # Verificar si el grafo es acíclico usando DFS
    def aciclico(self):
        visitados = set()
        pila_recursion = set()

        def dfs(v):
            visitados.add(v)
            pila_recursion.add(v)
            for vecino in self.obtener_vecinos(v):
                if vecino not in visitados:
                    if dfs(vecino):
                        return True
                elif vecino in pila_recursion:
                    return True
            pila_recursion.remove(v)
            return False

        for vertice in self.lista_adyacencia:
            if vertice not in visitados:
                if dfs(vertice):
                    return False  # Hay ciclo
        return True  # No hay ciclo

    # Recorrido en anchura (BFS)
    def Rea(self, inicio):
        visitados = set()
        cola = deque([inicio])
        visitados.add(inicio)
        resultado = []

        while cola:
            v = cola.popleft()
            resultado.append(v)
            for vecino in self.obtener_vecinos(v):
                if vecino not in visitados:
                    cola.append(vecino)
                    visitados.add(vecino)
        return resultado

    # Recorrido en profundidad (DFS)
    def Rep(self, inicio):
        visitados = set()
        resultado = []

        def dfs(v):
            visitados.add(v)
            resultado.append(v)
            for vecino in self.obtener_vecinos(v):
                if vecino not in visitados:
                    dfs(vecino)

        dfs(inicio)
        return resultado

# Ejemplo de uso:
if __name__ == "__main__":
    grafo = GrafoEncadenado()
    grafo.agregar_vertice('A')
    grafo.agregar_vertice('B')
    grafo.agregar_vertice('C')
    grafo.agregar_vertice('D')

    grafo.agregar_arista('A', 'B')
    grafo.agregar_arista('B', 'C')
    grafo.agregar_arista('C', 'A')
    grafo.agregar_arista('D', 'A')
    grafo.agregar_arista('D', 'C')
    grafo.agregar_arista('A', 'D')

    grafo.imprimir_grafo()

    print("Camino de A a C:", grafo.camino('A', 'C'))  # Debe retornar ['A', 'B', 'C']
    print("Es conexo:", grafo.conexo())  # Debe retornar True
    print("Es acíclico:", grafo.aciclico())  # Debe retornar False (hay ciclos)
    print("Recorrido en anchura desde A:", grafo.Rea('A'))  # Debe retornar ['A', 'B', 'D', 'C']
    print("Recorrido en profundidad desde A:", grafo.Rep('A'))  # Puede retornar ['A', 'B', 'C', 'D'] u otra variante