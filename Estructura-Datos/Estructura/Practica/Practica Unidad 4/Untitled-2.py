class Nodo:
    def __init__(self, key):
        self.key = key  # Valor del nodo
        self.con = 1  # Contador de ocurrencias
        self.bal = 0  # Balance del nodo
        self.izq = None  # Hijo izquierdo
        self.der = None  # Hijo derecho

def crear():
    return None

def insertar(raiz, valor, altura_cambio):
    if raiz is None:  # Si encontramos un espacio vacío, creamos un nuevo nodo
        raiz = Nodo(valor)
        altura_cambio[0] = True  # La altura ha cambiado
    elif valor < raiz.key:
        # Insertar en el subárbol izquierdo
        raiz.izq = insertar(raiz.izq, valor, altura_cambio)
        if altura_cambio[0]:  # Si la altura cambió, ajustamos el balance
            if raiz.bal == 1:
                raiz.bal = 0
                altura_cambio[0] = False
            elif raiz.bal == 0:
                raiz.bal = -1
            else:
                raiz = rotacion_izq(raiz, altura_cambio)
    elif valor > raiz.key:
        # Insertar en el subárbol derecho
        raiz.der = insertar(raiz.der, valor, altura_cambio)
        if altura_cambio[0]:
            if raiz.bal == -1:
                raiz.bal = 0
                altura_cambio[0] = False
            elif raiz.bal == 0:
                raiz.bal = 1
            else:
                raiz = rotacion_der(raiz, altura_cambio)
    else:
        raiz.con += 1  # Incrementar la ocurrencia si el valor ya existe
    return raiz

def rotacion_izq(nodo, altura_cambio):
    hijo_izq = nodo.izq
    if hijo_izq.bal == -1:  # Rotación simple
        nodo.izq = hijo_izq.der
        hijo_izq.der = nodo
        nodo.bal = 0
        nodo = hijo_izq
    else:  # Rotación doble
        temp = hijo_izq.der
        hijo_izq.der = temp.izq
        temp.izq = hijo_izq
        nodo.izq = temp.der
        temp.der = nodo
        nodo = ajustar_balance(nodo, hijo_izq, temp)
    nodo.bal = 0
    altura_cambio[0] = False
    return nodo

def rotacion_der(nodo, altura_cambio):
    hijo_der = nodo.der
    if hijo_der.bal == 1:  # Rotación simple
        nodo.der = hijo_der.izq
        hijo_der.izq = nodo
        nodo.bal = 0
        nodo = hijo_der
    else:  # Rotación doble
        temp = hijo_der.izq
        hijo_der.izq = temp.der
        temp.der = hijo_der
        nodo.der = temp.izq
        temp.izq = nodo
        nodo = ajustar_balance(nodo, hijo_der, temp)
    nodo.bal = 0
    altura_cambio[0] = False
    return nodo

def ajustar_balance(nodo, hijo1, hijo2):
    if hijo2.bal == -1:
        nodo.bal = 1
    else:
        nodo.bal = 0
    if hijo2.bal == 1:
        hijo1.bal = -1
    else:
        hijo1.bal = 0
    return hijo2

def mostrar(nodo):
    if nodo is not None:
        print(f"{nodo.key} (Balance: {nodo.bal})", end=" -> ")
        mostrar(nodo.izq)
        mostrar(nodo.der)

# Lote de pruebas
arbol = crear()

# Insertar varios valores para formar un árbol AVL
valores = [30, 20, 10, 25, 40, 50, 5]
for valor in valores:
    arbol = insertar(arbol, valor, [False])

# Mostrar el árbol tras las inserciones
print("Recorrido del árbol en preorden:")
mostrar(arbol)
