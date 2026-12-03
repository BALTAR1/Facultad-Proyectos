from collections import deque  # Importa deque para usarlo como cola en el recorrido en anchura (BFS).

class GrafoSecuencial:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.matriz_adyacencia = [[0] * num_vertices for _ in range(num_vertices)]

    def agregar_arista(self, origen, destino):
        self.matriz_adyacencia[origen][destino] = 1
        self.matriz_adyacencia[destino][origen] = 1

    def eliminar_arista(self, origen, destino):
        self.matriz_adyacencia[origen][destino] = 0
        self.matriz_adyacencia[destino][origen] = 1
        
    def existe_arista(self, origen, destino):
        return self.matriz_adyacencia[origen][destino] == 1

    def obtener_vecinos(self, vertice):
        vecinos = []
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[vertice][i] == 1:
                vecinos.append(i)
        return vecinos

    # Función GradEnt: Determina el grado de entrada de un nodo u.
    def GradEnt(self, u):
        grado_entrada= 0
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[i][u]==1:
                grado_entrada +=1
        return grado_entrada

    # Función GradSal: Determina el grado de salida de un nodo u.
    def GradSal(self, u):
        grado_salida= 0
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[u][i]==1:
                grado_salida +=1
        return grado_salida

    # Función NodoF: Evalúa si un nodo es fuente (grado de entrada 0 y grado de salida > 0).
    def NodoF(self, u):
        # Verificar que no hay aristas entrantes
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[i][u] == 1:
                return False
        # Verificar que hay al menos una arista saliente
        for j in range(self.num_vertices):
            if self.matriz_adyacencia[u][j] == 1:
                return True
        return False
    
    def nodoF(self,u):
        return self.GradEnt(u) == 0 and self.GradSal(u) > 0

    
   # Función NodoS sin verificación adicional de aristas entrantes
    def NodoS(self, u):
        # Verificar que no hay aristas salientes
        for j in range(self.num_vertices):
            if self.matriz_adyacencia[u][j] == 1:
                return False  # Si tiene alguna arista saliente, no es sumidero
        # Verificar que hay al menos una arista entrante
        for i in range(self.num_vertices):
            if self.matriz_adyacencia[i][u] == 1:
                return True  # Si tiene al menos una arista entrante y no tiene salientes, es sumidero
        return False  # Si no tiene ninguna arista entrante, no es sumidero    
          
    def nodoS(self,u):
        return self.GradEnt(u) > 0 and self.GradSal(u) == 0
        
    def camino(self, u, v):
        visitados = [False] * self.num_vertices  # Inicializa una lista para marcar vértices visitados
        pila = [(u, [u])]  # Inicia una pila con el vértice de inicio y su camino

        while pila:
            actual, camino = pila.pop()  # Saca el último elemento de la pila (vertice actual y su camino)
            if actual == v:  # Si el vértice actual es el destino
                return camino  # Devuelve el camino encontrado
            visitados[actual] = True  # Marca el vértice actual como visitado
            for vecino in self.obtener_vecinos(actual):  # Recorre los vecinos del vértice actual
                if not visitados[vecino]:  # Si el vecino no ha sido visitado
                    pila.append((vecino, camino + [vecino]))  # Agrega el vecino y el nuevo camino a la pila
        return f"No existe camino de {u} a {v}"  # Si no se encuentra camino, devuelve un mensaje

    def conexo(self):
        visitados = [False] * self.num_vertices  # Inicializa una lista para marcar vértices visitados
        cola = ([0])  # Crea una cola e inserta el primer vértice (0) en ella
        visitados[0] = True  # Marca el primer vértice como visitado

        while cola:
            v = cola.pop()  # Saca el primer elemento de la cola
            for vecino in self.obtener_vecinos(v):  # Recorre los vecinos del vértice actual
                if not visitados[vecino]:  # Si el vecino no ha sido visitado
                    visitados[vecino] = True  # Marca el vecino como visitado
                    cola.append(vecino)  # Agrega el vecino a la cola para explorar sus vecinos más adelante

        return all(visitados)  # Retorna True si todos los vértices han sido visitados (grafo conexo), de lo contrario, False

    
    def Rea(self, inicio):
        visitados = [False] * self.num_vertices  # Inicializa una lista para marcar los vértices visitados
        cola = deque([inicio])  # Crea una cola e inserta el vértice de inicio en ella
        visitados[inicio] = True  # Marca el vértice de inicio como visitado
        resultado = []  # Inicializa una lista para almacenar el orden de los vértices visitados

        while cola:
            v = cola.popleft()  # Extrae el primer elemento de la cola
            resultado.append(v)  # Agrega el vértice extraído a la lista de resultado
            for vecino in self.obtener_vecinos(v):  # Recorre los vecinos del vértice actual
                if not visitados[vecino]:  # Si el vecino no ha sido visitado
                    cola.append(vecino)  # Lo agrega a la cola para visitarlo luego
                    visitados[vecino] = True  # Marca el vecino como visitado
        return resultado  # Retorna la lista con el orden de los vértices visitados (recorrido en anchura)

    def Rep(self, inicio):
        visitados = [False] * self.num_vertices  # Inicializa una lista para marcar los vértices visitados
        pila = [inicio]  # Crea una pila e inserta el vértice de inicio en ella
        resultado = []  # Inicializa una lista para almacenar el orden de los vértices visitados

        while pila:
            v = pila.pop()  # Extrae el último elemento de la pila
            if not visitados[v]:  # Si el vértice aún no ha sido visitado
                visitados[v] = True  # Marca el vértice como visitado
                resultado.append(v)  # Agrega el vértice a la lista de resultado
                for vecino in reversed(self.obtener_vecinos(v)):  # Recorre los vecinos del vértice actual en orden inverso
                    if not visitados[vecino]:  # Si el vecino no ha sido visitado
                        pila.append(vecino)  # Lo agrega a la pila para visitarlo luego
        return resultado  # Retorna la lista con el orden de los vértices visitados (recorrido en profundidad)


    def mostrar(self):
        for fila in self.matriz_adyacencia:
            print(fila)

if __name__=='__main__':

    grafo = GrafoSecuencial(4)

    grafo.agregar_arista(0, 1)
    grafo.agregar_arista(0, 2)
    #grafo.agregar_arista(2, 0)
    grafo.agregar_arista(2, 3)
    grafo.agregar_arista(1, 0)
    grafo.agregar_arista(1, 3)
    #grafo.agregar_arista(3, 1)

    # Mostrar la matriz de adyacencia
    grafo.mostrar()
    print("\n")

    # Ejemplo de uso de las funciones añadidas
    print(grafo.obtener_vecinos(1))
    print("Grado de entrada de 2:", grafo.GradEnt(2))
    print("Grado de salida de 2:", grafo.GradSal(2))
    print("El nodo 0 es fuente:", grafo.nodoF(0))
    print("El nodo 3 es sumidero:", grafo.nodoS(3))
    print(grafo.camino(0,3))
    print(grafo.conexo())
    #print(grafo.aciclico())
    print(grafo.Rea(0))
    print(grafo.Rep(0))





"""def aciclico(self):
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
                            return
                    en_pila[actual] = False
        print("No se encontró ningún ciclo, el grafo es acíclico.")"""