from collections import deque, defaultdict

class GrafoEncadenado:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.lista_adyacencia = defaultdict(list)

    def agregar_arista(self, origen, destino):
        self.lista_adyacencia[origen].append(destino)

    def eliminar_arista(self, origen, destino):
        if destino in self.lista_adyacencia[origen]:
            self.lista_adyacencia[origen].remove(destino)

    def existe_arista(self, origen, destino):
        return destino in self.lista_adyacencia[origen]

    def obtener_vecinos(self, vertice):
        return self.lista_adyacencia[vertice]

    # Función GradEnt: Calcula el grado de entrada de un nodo u
    def GradEnt(self, u):
        grado_entrada = 0
        for vecinos in self.lista_adyacencia.values():
            if u in vecinos:
                grado_entrada += 1
        return grado_entrada

    # Función GradSal: Calcula el grado de salida de un nodo u
    def GradSal(self, u):
        return len(self.lista_adyacencia[u])

    # Función NodoF: Verifica si un nodo es fuente
    def NodoF(self, u):
        return self.GradEnt(u) == 0 and self.GradSal(u) > 0

    # Función NodoS: Verifica si un nodo es sumidero
    def NodoS(self, u):
        return self.GradEnt(u) > 0 and self.GradSal(u) == 0

    # Función camino: Encuentra un camino entre dos nodos usando DFS
    def camino(self, u, v):
        visitados = [False] * self.num_vertices
        pila = [(u, [u])]

        while pila:
            actual, camino = pila.pop()
            if actual == v:
                return camino
            visitados[actual] = True
            for vecino in self.obtener_vecinos(actual):
                if not visitados[vecino]:
                    pila.append((vecino, camino + [vecino]))
        return f"No existe camino de {u} a {v}"

    # Función conexo: Verifica si el grafo es conexo usando BFS
    def conexo(self):
        visitados = [False] * self.num_vertices
        cola = deque([0])
        visitados[0] = True

        while cola:
            v = cola.popleft()
            for vecino in self.obtener_vecinos(v):
                if not visitados[vecino]:
                    visitados[vecino] = True
                    cola.append(vecino)
                    
        return all(visitados)

    # Función aciclico: Verifica si el grafo es acíclico
    def aciclico(self):
        visitados = [False] * self.num_vertices
        en_pila = [False] * self.num_vertices

        for i in range(self.num_vertices):
            if not visitados[i]:
                pila = [(i, -1)]
                while pila:
                    actual, padre = pila.pop()
                    if not visitados[actual]:
                        visitados[actual] = True
                        en_pila[actual] = True
                    for vecino in self.obtener_vecinos(actual):
                        if not visitados[vecino]:
                            pila.append((vecino, actual))
                        elif en_pila[vecino] and vecino != padre:
                            print("El grafo no es acíclico, tiene un ciclo.")
                            return False
                    en_pila[actual] = False
        print("No se encontró ningún ciclo, el grafo es acíclico.")
        return True

    # Recorrido en anchura (BFS) - Rea
    def Rea(self, inicio):
        visitados = [False] * self.num_vertices
        cola = deque([inicio])
        visitados[inicio] = True
        resultado = []

        while cola:
            v = cola.popleft()
            resultado.append(v)
            for vecino in self.obtener_vecinos(v):
                if not visitados[vecino]:
                    cola.append(vecino)
                    visitados[vecino] = True
        return resultado

    # Recorrido en profundidad (DFS) - Rep
    def Rep(self, inicio):
        visitados = [False] * self.num_vertices
        pila = [inicio]
        resultado = []

        while pila:
            v = pila.pop()
            if not visitados[v]:
                visitados[v] = True
                resultado.append(v)
                for vecino in reversed(self.obtener_vecinos(v)):
                    if not visitados[vecino]:
                        pila.append(vecino)
        return resultado

    # Mostrar lista de adyacencia
    def mostrar(self):
        for vertice, vecinos in self.lista_adyacencia.items():
            print(f"{vertice}: {vecinos}")

# Ejemplo de uso del grafo encadenado
grafo = GrafoEncadenado(4)

grafo.agregar_arista(0, 1)
grafo.agregar_arista(0, 2)
grafo.agregar_arista(2, 3)
#grafo.agregar_arista(1, 0)
grafo.agregar_arista(1, 3)

# Mostrar la lista de adyacencia
grafo.mostrar()
print("\n")

# Ejemplo de uso de las funciones añadidas
print("Grado de entrada de 2:", grafo.GradEnt(2))
print("Grado de salida de 2:", grafo.GradSal(2))
print("El nodo 0 es fuente:", grafo.NodoF(0))
print("El nodo 3 es sumidero:", grafo.NodoS(3))
print("Camino de 0 a 3:", grafo.camino(0, 3))
print("El grafo es conexo:", grafo.conexo())
print("El grafo es acíclico:", grafo.aciclico())
print("Recorrido en anchura desde 0:", grafo.Rea(0))
print("Recorrido en profundidad desde 0:", grafo.Rep(0))
