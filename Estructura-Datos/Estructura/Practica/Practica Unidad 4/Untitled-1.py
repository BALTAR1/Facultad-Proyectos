class Nodo:
    def __init__(self, valor) -> None:
        self.valor = valor
        self.izquierda = None
        self.derecha = None

    def getValor(self):
        return self.valor
     
    def getIzquierda(self):
        return self.izquierda
    
    def getDerecha(self):
        return self.derecha
    
    def cargarValor(self,x):
        self.valor = x

    def cargarIzquierda(self,x):
        self.izquierda = x

    def cargarDerecha(self,x):
        self.derecha = x

class ArbolBinarioBusqueda:
    def __init__(self) -> None:
        self.raiz = None

    def vacio(self):
        if self.raiz is None:
            return
        
    def obtener_Raiz(self):
        return self.raiz
    
    def insertarRaiz(self,x):
        nuevo_nodo = Nodo(x)
        self.raiz = nuevo_nodo
    
    def insertar_nodos(self,clave, nodo_raiz):
        if nodo_raiz is None:
            self.insertarRaiz(clave)
        else:
            if clave < nodo_raiz.getValor():
                if nodo_raiz.getIzquierda() is None:
                    nodo_raiz.cargarIzquierda(clave)
                else:
                    self.insertar_nodos(clave, nodo_raiz.getIzquierda())
            else:
                if nodo_raiz.getDerecha() is None:
                    nodo_raiz.cargarDerecha(clave)
                else:
                    self.insertarRaiz(clave, nodo_raiz.getDerecha())

    def mostrar_arbol_InOrden(self):
        if self.raiz.getValor() != None:
            self.mostrar_arbol_InOrden(self.raiz.getIzquierda())
            print(self.raiz.getValor())
            self.mostrar_arbol_InOrden(self.raiz.getDerecha())

    def mostrar_arbol_PreOrden(self):
        if self.raiz.getValor() != None:
            print(self.raiz.getValor())
            self.mostrar_arbol_PreOrden(self.raiz.getIzquierda())
            self.mostrar_arbol_PreOrden(self.raiz.getDerecha())

    def mostrar_arbol_PostOrden(self):
        if self.raiz.getValor() != None:
            self.mostrar_arbol_PreOrden(self.raiz.getIzquierda())
            self.mostrar_arbol_PreOrden(self.raiz.getDerecha())
            print(self.raiz.getValor())

    def suprimir(self, x, nodo):
        if nodo is None:  # Caso base: nodo no encontrado
            return nodo
        if x < nodo.valor:  # Buscar en el subárbol izquierdo
            nodo.izquierda = self.suprimir(x, nodo.izquierda)
        elif x > nodo.valor:  # Buscar en el subárbol derecho
            nodo.derecha = self.suprimir(x, nodo.derecha)
        else:  # Nodo encontrado
            if nodo.izquierda is None:  # Un hijo o ninguno
                return nodo.derecha
            elif nodo.derecha is None:
                return nodo.izquierda
            # Dos hijos: encontrar el sucesor
            temp = nodo.derecha
            while temp.izquierda:
                temp = temp.izquierda
            nodo.valor = temp.valor  # Copiar el valor del sucesor
            nodo.derecha = self.suprimir(temp.valor, nodo.derecha)  # Eliminar el sucesor
        return nodo
    
    def hijo(self,x,z):
        if z < self.raiz.getValor():
            return self.hijo(self.raiz.getIzquierda(),x,z)
        elif z > self.raiz.getValor():
            return self.hijo(self.raiz.getDerecha(),x,z)
        else:
            if z == self.raiz.getValor():
                if x == self.raiz.getDerecha() or x == self.raiz.getIzquierda():
                    return True
                else:
                    return False
    
    #def padre(self,A,hijo,padre) donde A sera la raiz que le pasaremos a traves del main
    def padre(self,hijo,padre):
        if padre < self.raiz.getValor():
            return self.padre(self.raiz.getIzquierda(),padre,hijo)
        elif padre > self.raiz.getValor():
            return self.padre(self.raiz.getDerecha(),padre,hijo)
        else:
            if padre == self.raiz.getValor():
                hijo_derecho = self.raiz.getDerecha()
                hijo_izquierdo = self.raiz.getIzquierda()
                if hijo_derecho.getValor() == hijo or hijo_izquierdo.getValor() == hijo:
                    return True
                else:
                    return False
                
    #se puede crear un metodo para generar una recursion mas limpia

    def Hoja(self,A,x):
        if A is None:
            return 
        else:
            if x < A.getValor():
                return self.Hoja(A.getIzquierda(),x)
            elif x > A.getValor():
                return self.Hoja(A.getDerecha(),x)
            else:
                if x == A.getValor():
                    print("¿Este nodo es hoja?")
                    if A.getIzquierda is None and A.getDerecha() is None:
                        return True
                    else:
                        return False
    
    def Altura(self,A):
        return 1 + max(self.Altura(A.getIzquierda()),self.Altura(A.getDerecho()))
    
    def Camino(self,A,x,z):
        camino = []
        if x < A.getValor():
            return self.Camino(A.getIzquierdo(),x,z)
        elif x > A.getVAlor():
            return self.Camino(A.getDerecho(),x,z)
        else:
            if x == A.getValor():
                punto_partida = A.getValor()
                camino.append(punto_partida)
                #Comienza el camino desde x
                self._camino(camino,punto_partida,z)
            else:
                return False

    def _camino(self, lista, nodo_actual, z):
        if nodo_actual.getValor() == z:
            return True
        if z < nodo_actual.getValor():
            lista.append(nodo_actual.getIzquierda()) 
            return self._camino(lista, nodo_actual.getIzquierda(), z)
        elif z > nodo_actual.getValor():
            lista.append(nodo_actual.getDerecha())  
            return self._camino(lista, nodo_actual.getDerecha(), z)
        return False










            


            
            





    

    
            

