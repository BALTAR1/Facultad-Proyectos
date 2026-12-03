#----- Ejercicio 1 ------
# Item A Objeto de datos ABB
class Nodo:
    __dato:int
    __subArbol_izq:object
    __subArbol_der:object
    
    def __init__(self,dato):
        self.__dato=dato
        self.__subArbol_izq= None
        self.__subArbol_der= None

class ArbolBinarioBusqueda:
    __raiz:Nodo

    def __init__(self):
        self.__raiz= None

#Item B Luego de ingresar 2 claves por teclado,la segunda clave es descendiente directo de la primer clave.
    def buscar(self,subarbol,clave):
            if subarbol is None:
                print('Elmento no encontrado!')
            else:
                if clave == subarbol.getDato():
                    return subarbol
                elif clave > subarbol.getDato():
                    subarbol = self.buscar(subarbol.getDerecha(),clave)
                else:
                    subarbol = self.buscar(subarbol.getIzquierda(),clave)
            return subarbol
    # T(n) = 3n + 1 -> O(n)
    
    def padre(self,padre,hijo):
        nodo_padre= self.buscar(self.__raiz,padre)
        bandera=False
        if nodo_padre is not None:
            izq= nodo_padre.getIzquierda()
            der= nodo_padre.getDerecha()
            bandera= (izq!=None and izq.getDato()==hijo) or (der!=None and der.getDato()==hijo)
        return bandera
    # T(n) = 3n + 4 -> O(n)

#Operación recursiva que retorne la cantidad de descendientes de un nodo cuya clave se ingresa previamente por teclado
def contar_descendientes(self, clave: int) -> int:
    nodo = self.buscar(self.darRaiz(), clave)
    if nodo is None:
        return 0
    return self._contar_nodos(nodo) - 1
# T(n) = 3n + k -> O(n)

def _contar_nodos(self, nodo: Nodo) -> int:
    if nodo is None:
        return 0
    left = nodo.getIzq()
    right = nodo.getDer()
    return 1 + self._contar_nodos(left) + self._contar_nodos(right)
# T(k) = k -> O(k)

#Calcula en forma recursiva el grado de un nodo cuya clave se ingresa previamente por teclado 
def grado_por_clave(self, clave: int) -> int:
    nodo = self.buscar(self.darRaiz(), clave)
    if nodo is None:
        return -1
    grado = 0
    if nodo.getIzq() is not None:
        grado += 1
    if nodo.getDer() is not None:
        grado += 1
    return grado
# T(n) = 3n + 3 -> O(n)
#Operacion recursiva que imprima todos los nodos hojas 
def imprimir_hojas(self, visit=None):
    if visit is None:
        visit = lambda x: print(x)
    self._imprimir_hojas(self.darRaiz(), visit)
# T(n) = n -> O(n)

def _imprimir_hojas(self, nodo: Nodo, visit):
    if nodo is None:
        return
    izq = nodo.getIzq()
    der = nodo.getDer()
    if izq is None and der is None:
        visit(nodo.getValor())
        return
    if izq is not None:
        self._imprimir_hojas(izq, visit)
    if der is not None:
        self._imprimir_hojas(der, visit)
# T(k) = k -> O(k)