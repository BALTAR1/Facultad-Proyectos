class DigrafoEncadenado:
    def __init__(self, numero_vertices):
        self.numero_vertices = numero_vertices
        self.lista_adyacencia = [[] for _ in range(numero_vertices)]

    def insertar(self, u, v):
        # Añadir una arista dirigida de u a v
        self.lista_adyacencia[u].append(v)

    def mostrar(self):
        for i in range(self.numero_vertices):
            print(f"{i} -> {self.lista_adyacencia[i]}")

    def grado_salida(self, u):
        contador = 0
        for vecinos in self.lista_adyacencia[u]:
            if vecinos is not None:
                contador += 1
        return contador
    
    def grado_entrada(self, u):
        # El grado de entrada es el número de veces que u aparece en las listas de adyacencia
        contador = 0
        for vecinos in self.lista_adyacencia:
            if u in vecinos:
                contador += 1
        return contador

    def nodo_fuente(self, u):
        # Verificar si u es un nodo fuente
        if self.grado_salida(u) > 0 and self.grado_entrada(u) == 0:
            print(f"El nodo {u} es un nodo fuente")
        else:
            print(f"El nodo {u} no es un nodo fuente")

    def nodo_sumidero(self, u):
        # Verificar si u es un nodo sumidero
        if self.grado_salida(u) == 0 and self.grado_entrada(u) > 0:
            print(f"El nodo {u} es un nodo sumidero")
        else:
            print(f"El nodo {u} no es un nodo sumidero")

    def camino(self, u, v):
        # Búsqueda de un camino de u a v usando DFS iterativo
        pila = [u]
        visitados = [False] * self.numero_vertices
        visitados[u] = True

        while pila:
            actual = pila.pop()
            if actual == v:
                return True  # Camino encontrado

            # Agregar vecinos no visitados a la pila
            for vecino in self.lista_adyacencia[actual]:
                if not visitados[vecino]:
                    pila.append(vecino)
                    visitados[vecino] = True

        return False  # No se encontró un camino

if __name__ == "__main__":
    # Crear un dígrafo con 3 vértices
    digrafo = DigrafoEncadenado(3)
    # Agregar aristas dirigidas
    digrafo.insertar(0, 1)
    digrafo.insertar(0, 2)
    digrafo.insertar(1, 2)

    # Mostrar el dígrafo
    print("Lista de adyacencia:")
    digrafo.mostrar()

    # Grado de salida del nodo 0
    salida = digrafo.grado_salida(0)
    print("El grado de salida del nodo 0 es:", salida)

    # Grado de entrada del nodo 2
    entrada = digrafo.grado_entrada(2)
    print("El grado de entrada del nodo 2 es:", entrada)

    # Verificar si el nodo 0 es un nodo fuente
    digrafo.nodo_fuente(0)

    # Verificar si el nodo 2 es un nodo sumidero
    digrafo.nodo_sumidero(2)

    # Verificar si existe un camino de 0 a 2
    print("Existe un camino de 0 a 2:", digrafo.camino(0, 2))

    
