#-----Ejercicio 2----------Digrafo formado por N nodos 
#Item A Objeto de datos 
import numpy as np
class DigrafoSecuencial:
    __numNodos:int
    __grafo: np.ndarray
    def __init__(self,numNodos):
        self.__numNodos= numNodos
        self.__grafo= np.zeros([numNodos,numNodos],dtype=object)
#Item B Especifique e implemente la operecion que muestre todos los nodos fuentes
    def gradoSalida(self,nodo):
        cont=0
        for i in range(self.__numNodos):
            if self.__grafo[nodo-1][i]==1:
                cont+=1
        return cont
    def gradoEntrada(self,nodo):
        cont=0
        for i in range(self.__numNodos):
            if self.__grafo[i][nodo-1]==1:
                cont+=1
        return cont
    def mostrar_sumideros(self):
        for i in range(self.__numNodos):
            if self.gradoEntrada(i+1)>0 and self.gradoSalida(i+1)==0:
                print(i+1)
#Especifique e implemente la operacion que muestre todos los nodos sumideros 
    def mostrar_sumideros(self):
       for i in range(self.__numNodos):
        nodo = i + 1  # ajusta si tus nodos son 0-based (usa i en ese caso)
        if self.gradoSalida(nodo) == 0 and self.gradoEntrada(nodo) > 0:
            print(nodo)
#Recorridos DFS y BFS
    def bfs(self,inicio):
        i_inicio = self.vertices.index(inicio)
        visitado = np.zeros(self.n,dtype=bool)
        cola = Cola (self.n) # type: ignore
        cola.insertar (i_inicio)
        visitado [i_inicio] = True
        print("Recorrido BFS: ", end="")
        while not cola.vacia():
            v = cola.suprimir()
            print (self.vertices [v], end=" ")
            for j in range (self.n):
                if self.matriz [v][j] == 1 and not visitado [j]:
                    cola.insertar (j)
                    visitado [j] = True
        print()
    def dfs(self,inicio):
        i_inicio = self.vertices.index(inicio)
        visitado = np.zeros(self.n,dtype=bool)
        def _dfs(v):
            visitado [v] = True
            print (self.vertices [v], end=" ")
            for j in range (self.n):
                if self.matriz [v][j] == 1 and not visitado [j]:
                    _dfs (j)
        print("Recorrido DFS: ", end="")
        _dfs (i_inicio)
        print()
     #Posibles preuntas de digrafos
    # 1) Mostrar todos los nodos sumidero
    def mostrar_sumideros(self):
        sumideros = [u for u in range(self.numero_vertices)
                     if self.grado_salida(u) == 0 and self.grado_entrada(u) > 0]
        for s in sumideros:
            print(f"Nodo sumidero: {s}")
        return sumideros
    # 2) Mostrar todos los nodos fuente
    def mostrar_fuentes(self):
        fuentes = [u for u in range(self.numero_vertices)
                   if self.grado_salida(u) > 0 and self.grado_entrada(u) == 0]
        for f in fuentes:
            print(f"Nodo fuente: {f}")
        return fuentes
    # 3) Generar (reinicializar) la matriz de adyacencia (la inicialización ya se hace en el constructor)
    def generar_matriz_adyacencia(self):
        self.matriz = [[0] * self.numero_vertices for _ in range(self.numero_vertices)]
        return self.matriz
    # 4) Mostrar los adyacentes de un nodo
    def adyacentes(self, u):
        vecinos = [v for v in range(self.numero_vertices) if self.matriz[u][v] == 1]
        for v in vecinos:
            print(f"Adyacente de {u}: {v}")
        return vecinos
    # 5) Agregar varias aristas (usa insertar)
    def agregar_aristas(self, aristas):
        """
        aristas: iterable de tuplas (u, v)
        """
        for (u, v) in aristas:
            self.insertar(u, v)
        return None
 #Cuando nos pregunten cual es la estructura mas optima para digrafo , la mas optima es la lista encadenada por q es complejidad lineal
 #por q cuando usas la matriz la complejidad es cuadratica pero como ella corrige dice q eligamos la estructura q nos acordemos(sara)