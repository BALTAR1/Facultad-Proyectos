from nodo import Nodo
def imprimir_hojas(self, nodo: Nodo):
    # imprime todos los nodos hoja del subárbol cuya raíz es `nodo`
    if nodo:
        if self.grado(nodo) == 0:
            print(nodo.getValor())
        self.imprimir_hojas(nodo.getIzq())
        self.imprimir_hojas(nodo.getDer())


def imprimir_grado_rec(self, nodo: Nodo, valor: int):
    # busca recursivamente el nodo con `valor` y cuando lo encuentra imprime su grado
    if not nodo:
        return
    if nodo.getValor() == valor:
        print(self.grado(nodo))
    elif valor < nodo.getValor():
        self.imprimir_grado_rec(nodo.getIzq(), valor)
    else:
        self.imprimir_grado_rec(nodo.getDer(), valor)

def cantidad_descendientes(self, valor: int) -> int:
    # devuelve la cantidad de descendientes (excluyendo al propio nodo) de la clave `valor`
    nodo = self.buscar(self.darRaiz(), valor)
    if not nodo:
        return 0
    def contar(n: Nodo) -> int:
        if not n:
            return 0
        return 1 + contar(n.getIzq()) + contar(n.getDer())
    return contar(nodo) - 1

def es_hijo_directo(self, padre_val: int, hijo_val: int) -> bool:
    nodo_padre = self.buscar(self.darRaiz(), padre_val)
    if not nodo_padre:
        return False
    if nodo_padre.getIzq() and nodo_padre.getIzq().getValor() == hijo_val:
        return True
    if nodo_padre.getDer() and nodo_padre.getDer().getValor() == hijo_val:
        return True
    return False

def contar_un_solo_descendiente(self, nodo: Nodo) -> int:
    if not nodo:
        return 0
    cuenta = 1 if self.grado(nodo) == 1 else 0
    cuenta += self.contar_un_solo_descendiente(nodo.getIzq())
    cuenta += self.contar_un_solo_descendiente(nodo.getDer())
    return cuenta

def imprimir_nodos_por_nivel(self, nodo: Nodo, nivel_objetivo: int, nivel_actual: int = 1):
    # imprime los nodos cuyo nivel (1 = raíz) es `nivel_objetivo`
    if not nodo:
        return
    if nivel_actual == nivel_objetivo:
        print(nodo.getValor())
    else:
        self.imprimir_nodos_por_nivel(nodo.getIzq(), nivel_objetivo, nivel_actual + 1)
        self.imprimir_nodos_por_nivel(nodo.getDer(), nivel_objetivo, nivel_actual + 1)

def imprimir_descendientes_terminales(self, valor: int):
    nodo = self.buscar(self.darRaiz(), valor)
    if not nodo:
        return
    def aux(n: Nodo):
        if not n:
            return
        if self.grado(n) == 0:
            print(n.getValor())
        aux(n.getIzq())
        aux(n.getDer())
    # Excluir el propio nodo (solo sus descendientes)
    aux(nodo.getIzq())
    aux(nodo.getDer())

def mostrar_grado(self, valor: int):
    nodo = self.buscar(self.darRaiz(), valor)
    if not nodo:
        print("El nodo no existe")
    else:
        print(self.grado(nodo))

def mostrar_padre_hermano(self, valor: int):
    # buscar nodo y su padre recorriendo desde la raíz
    if not self.darRaiz():
        print("Árbol vacío")
        return
    padre = None
    actual = self.darRaiz()
    while actual and actual.getValor() != valor:
        padre = actual
        if valor < actual.getValor():
            actual = actual.getIzq()
        else:
            actual = actual.getDer()
    if not actual:
        print("El nodo no existe en el árbol")
        return
    if not padre:
        print("El nodo es la raíz, no tiene padre ni hermano")
        return
    print("Padre:", padre.getValor())
    # determinar hermano
    hermano = None
    if padre.getIzq() and padre.getIzq().getValor() == valor:
        hermano = padre.getDer()
    else:
        hermano = padre.getIzq()
    if hermano:
        print("Hermano:", hermano.getValor())
    else:
        print("No tiene hermano")

def contar_nodos(self, nodo: Nodo) -> int:
    if not nodo:
        return 0
    return 1 + self.contar_nodos(nodo.getIzq()) + self.contar_nodos(nodo.getDer())

def altura_arbol(self, nodo: Nodo) -> int:
    if not nodo:
        return 0
    izq = self.altura_arbol(nodo.getIzq())
    der = self.altura_arbol(nodo.getDer())
    return 1 + (izq if izq > der else der)

def mostrar_sucesores_directos(self, valor: int):
    nodo = self.buscar(self.darRaiz(), valor)
    if not nodo:
        print("El nodo no existe")
        return
    if nodo.getIzq():
        print("Hijo izquierdo (sucesor):", nodo.getIzq().getValor())
    else:
        print("No tiene hijo izquierdo")
    if nodo.getDer():
        print("Hijo derecho (sucesor):", nodo.getDer().getValor())
    else:
        print("No tiene hijo derecho")