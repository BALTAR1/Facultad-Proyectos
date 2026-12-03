class DigrafoSecuencial:
    # Declaración de atributos de la clase antes del constructor
    __numero_vertices: int
    __matriz: list

    def __init__(self, numero_vertices) -> None:
        self.__numero_vertices = numero_vertices
        self.__matriz = [[0] * self.__numero_vertices for _ in range(self.__numero_vertices)]
    # T(n) = n^2 -> O(n^2)

    def insertar(self,u,v):
        self.__matriz[u][v] = 1
    # T(n) = 1 -> O(1)

    def mostrar(self):
        for i in self.__matriz:
            print(i)
    # T(n) = n^2 -> O(n^2)

    def grado_salida(self, u):
        contador = 0
        for arista in range(len(self.__matriz)):
            if self.__matriz[u][arista] == 1:
                contador += 1
        return contador
    # T(n) = n -> O(n)
    
    def grado_entrada(self,u):
        contador = 0
        for entrada in range(len(self.matriz)):
            if self.matriz[entrada][u] == 1:
                contador += 1
        return contador
    # T(n) = n -> O(n)

    def nodo_fuente(self,u):
        salida = self.grado_salida(u)
        entrada = self.grado_entrada(u)
        if salida > 0 and entrada == 0:
            print(f"El nodo {u} es nodo fuente")
        else:
            print("No es nodo fuente")
        return 
    # T(n) = 2n + 3 -> O(n)

    def nodo_sumidero(self,u):
        salida = self.grado_salida(u)
        entrada = self.grado_entrada(u)
        if salida == 0 and entrada > 0:
            print(f"El nodo {u} es nodo  sumidero")
        else:
            print("No es nodo sumidero")
        return 
    # T(n) = 2n + 3 -> O(n)
    def camino(self, u, v):
            # Búsqueda iterativa (DFS) para encontrar un camino de u a v
            pila = [u]
            visitados = [False] * self.numero_vertices
            visitados[u] = True
            while pila:
                actual = pila.pop()
                if actual == v:
                    return True  # Camino encontrado

                # Agregar vecinos no visitados a la pila
                for vecino in range(self.numero_vertices):
                    if self.matriz[actual][vecino] == 1 and not visitados[vecino]:
                        pila.append(vecino)
                        visitados[vecino] = True
            return False
    # Coste (peor caso, usando matriz de adyacencia): se pueden visitar todos los vértices
    # y para cada vértice comprobar n vecinos -> T(n) = n * n + c = n^2 -> O(n^2)

if __name__ == "__main__":
    #Crear Matriz
    digrafo = DigrafoSecuencial(3)
    #Agregamos las aristas que son unidireccionales
    digrafo.insertar(0,1)
    digrafo.insertar(0,2)
    digrafo.insertar(1,2)
    #Mostramos la matriz
    digrafo.mostrar()
    #Veamos el grado de salida de un U
    salida = digrafo.grado_salida(0)
    print("El grado de salida es de:",salida)
    #Veamos si el u tiene entradas
    entradas = digrafo.grado_entrada(2)
    print("El grado de entrada es de:",entradas)
    #Veamos si el u es nodo fuetne
    digrafo.nodo_fuente(0)
    #Veamos si el u es nodo sumidero 
    digrafo.nodo_sumidero(2)


    