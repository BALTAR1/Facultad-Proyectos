class Grafo_Encadenado:
    def __init__(self, tamaño):
        self.__tamaño = tamaño
        self.lista_adyacencia = [[] for _ in range(tamaño)]  # Lista de adyacencia

    def insertar(self, u, v):
        # Añadir cada nodo a la lista de adyacencia del otro (grafo no dirigido)
        self.lista_adyacencia[u].append(v)
        self.lista_adyacencia[v].append(u)

    def mostrar(self):
        for i in range(self.__tamaño):
            print(f"{i} -> {self.lista_adyacencia[i]}")


    def nodo_adyacente(self, u):
        # Retorna los nodos adyacentes al nodo u
        while self.lista_adyacencia:
            return self.lista_adyacencia[u]
        else:
            print("No hay nodos adyacentes")

    def conexo(self):
        # Comprobar si el grafo es conexo usando una búsqueda en profundidad iterativa
        visitados = [False] * self.__tamaño
        pila = [0]  # Comenzamos desde el nodo 0

        while pila:
            nodo = pila.pop()
            
            if not visitados[nodo]:
                visitados[nodo] = True
                # Agregar todos los vecinos del nodo a la pila
                for vecino in self.lista_adyacencia[nodo]:
                    if not visitados[vecino]:
                        pila.append(vecino)

        # Comprobamos si todos los nodos fueron visitados
        if all(visitados):
            print("El grafo es conexo")
        else:
            print("El grafo es disconexo")


    def camino(self, inicio, destino, visitados=None):
        # Búsqueda de camino de `inicio` a `destino`
        if visitados is None:
            visitados = [False] * self.__tamaño
        
        visitados[inicio] = True
        if inicio == destino:
            return [inicio]

        for vecino in self.lista_adyacencia[inicio]:
            if not visitados[vecino]:
                resultado = self.camino(vecino, destino, visitados)
                if resultado:
                    return [inicio] + resultado

        return None  # No se encontró camino

    def bea(self, inicio):
        # Búsqueda en anchura (BFS)
        cola = [inicio]
        visitados = [False] * self.__tamaño
        visitados[inicio] = True

        while cola:
            nodo = cola.pop(0)
            print(nodo, end=" ")

            for vecino in self.lista_adyacencia[nodo]:
                if not visitados[vecino]:
                    cola.append(vecino)
                    visitados[vecino] = True

    def bep(self, inicio):
        # Búsqueda en profundidad (DFS) iterativa
        pila = [inicio]
        visitado = [False] * self.__tamaño

        while pila:
            nodo = pila.pop()
            if not visitado[nodo]:
                print(nodo, end=" ")
                visitado[nodo] = True

                # Agregar vecinos en orden inverso para procesar en orden correcto
                for vecino in reversed(self.lista_adyacencia[nodo]):
                    if not visitado[vecino]:
                        pila.append(vecino)

grafo = Grafo_Encadenado(4)
grafo.insertar(0, 1)
grafo.insertar(0, 3)
grafo.insertar(1, 2)
grafo.insertar(2, 3)

grafo.mostrar()

print("Nodos adyacentes a 0:", grafo.nodo_adyacente(0))
grafo.conexo()
print("Camino de 0 a 2:", grafo.camino(0, 2))
print("Búsqueda en Anchura desde 0:", end=" ")
grafo.bea(0)
print("\nBúsqueda en Profundidad desde 0:", end=" ")
grafo.bep(0)


