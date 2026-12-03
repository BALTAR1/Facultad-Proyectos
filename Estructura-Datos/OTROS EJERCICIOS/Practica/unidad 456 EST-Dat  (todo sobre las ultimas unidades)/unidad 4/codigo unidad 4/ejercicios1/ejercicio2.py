class Nodo:
    def __init__(self, clave):
        self.__clave = clave
        self.__izquierda = None
        self.__derecha = None

    # Métodos para acceder a los atributos privados
    def get_clave(self):
        return self.__clave

    def set_clave(self, clave):  # Nuevo método para establecer la clave
        self.__clave = clave

    def get_izquierda(self):
        return self.__izquierda

    def set_izquierda(self, nodo):
        self.__izquierda = nodo

    def get_derecha(self):
        return self.__derecha

    def set_derecha(self, nodo):
        self.__derecha = nodo


class ArbolBinarioBusqueda:
    def __init__(self):
        self.__raiz = None
 
    def insertar(self, clave):
    
        nuevo_nodo = Nodo(clave) #Inserta una nueva clave en el árbol 
    
        if self.__raiz is None:  # Si el árbol está vacío
            self.__raiz = nuevo_nodo  # La nueva clave se convierte en la raíz
            return
    
        actual = self.__raiz  # Empezamos desde la raíz
        while True:
            if clave < actual.get_clave():  # Si la clave es menor, vamos a la izquierda
                if actual.get_izquierda() is None:  # Si no hay hijo izquierdo, insertamos
                    actual.set_izquierda(nuevo_nodo)
                    return
                else:
                    actual = actual.get_izquierda()  # Seguimos hacia la izquierda
            elif clave > actual.get_clave():  # Si la clave es mayor, vamos a la derecha
                if actual.get_derecha() is None:  # Si no hay hijo derecho, insertamos
                    actual.set_derecha(nuevo_nodo)
                    return
                else:
                    actual = actual.get_derecha()  # Seguimos hacia la derecha

    def Buscarr(self, clave):
        """Busca una clave en el árbol y retorna True si la encuentra."""
        if self.__raiz is None:
            print("Árbol vacío")

        actual = self.__raiz
        while actual is not None:
            if clave == self.__raiz.get_clave():
                print("El elemento buscado está en la raíz:", clave)
                return True
            elif clave == actual.get_clave():  # Si la clave es igual al nodo actual
                print("Elemento encontrado:", clave)
                return True
            elif clave < actual.get_clave():  # Si la clave es menor, vamos a la izquierda
                actual = actual.get_izquierda()
            else:  # Si la clave es mayor, vamos a la derecha
                actual = actual.get_derecha()

        print("El elemento buscado no está en el árbol")
        return False
       
    def suprimir(self, clave):
        #Suprime un nodo con la clave especificada.
        if self.__raiz is None:
            print("Árbol vacío")
            return

        self.__raiz = self.__suprimir_nodo(self.__raiz, clave)

    def __suprimir_nodo(self, nodo, clave):
        if nodo is None:
            print("El elemento no está en el árbol")
            return nodo

        # Buscar el nodo a eliminar
        if clave < nodo.get_clave():
            nodo.set_izquierda(self.__suprimir_nodo(nodo.get_izquierda(), clave))
        elif clave > nodo.get_clave():
            nodo.set_derecha(self.__suprimir_nodo(nodo.get_derecha(), clave))
        else:
            # Nodo encontrado
            print(f"Elemento {nodo.get_clave()} suprimido")  # Imprimir el nodo que se elimina
            
            # Caso 1: Nodo sin hijos (hoja)
            if nodo.get_izquierda() is None and nodo.get_derecha() is None:
                return None
            
            # Caso 2: Nodo con un solo hijo
            if nodo.get_izquierda() is None:
                return nodo.get_derecha()  # Regresar el hijo derecho
            elif nodo.get_derecha() is None:
                return nodo.get_izquierda()  # Regresar el hijo izquierdo

            # Caso 3: Nodo con dos hijos
            sucesor = self.__min_valor_nodo(nodo.get_derecha())  # Encontrar el sucesor
            print(f"Reemplazando {nodo.get_clave()} con sucesor {sucesor.get_clave()}")
            nodo.set_clave(sucesor.get_clave())  # Utiliza el método set_clave para reemplazar el valor
            nodo.set_derecha(self.__suprimir_nodo(nodo.get_derecha(), sucesor.get_clave()))  # Eliminar el sucesor

        return nodo

    def __min_valor_nodo(self, nodo):
        actual = nodo
        while actual.get_izquierda() is not None:
            actual = actual.get_izquierda()
        return actual

    def hijo(self, clave, hijo):
        """Evalúa si 'hijo' es hijo de 'clave'."""
        nodo = self.__buscar_nodo(self.__raiz, clave)
        if nodo:
            if nodo.get_izquierda() and nodo.get_izquierda().get_clave() == hijo:
                return True
            if nodo.get_derecha() and nodo.get_derecha().get_clave() == hijo:
                return True
        return False

    def padre(self, clave):
        """Retorna el valor del nodo padre de 'clave'."""
        return self.__padre(self.__raiz, None, clave)

    def __padre(self, actual, parent, clave):
        if actual is None:
            return None
        if actual.get_clave() == clave:
            return parent.get_clave() if parent else None
        elif clave < actual.get_clave():
            return self.__padre(actual.get_izquierda(), actual, clave)
        else:
            return self.__padre(actual.get_derecha(), actual, clave)

    def altura(self):
        """Retorna la altura del árbol."""
        return self.__altura(self.__raiz)

    def __altura(self, nodo):
        if nodo is None:
            return 0
        return 1 + max(self.__altura(nodo.get_izquierda()), self.__altura(nodo.get_derecha()))
    
    def inorden(self):
        """Recorrido en Inorden."""
        return self.__inorden(self.__raiz)

    def __inorden(self, actual):
        resultado = []
        if actual is not None:
            resultado += self.__inorden(actual.get_izquierda())
            resultado.append(actual.get_clave())
            resultado += self.__inorden(actual.get_derecha())
        return resultado

    def preorden(self):
        """Recorrido en Preorden."""
        return self.__preorden(self.__raiz)

    def __preorden(self, actual):
        resultado = []
        if actual is not None:
            resultado.append(actual.get_clave())
            resultado += self.__preorden(actual.get_izquierda())
            resultado += self.__preorden(actual.get_derecha())
        return resultado


    def __buscar_nodo(self, actual, clave):
        """Busca y retorna el nodo con la clave especificada."""
        if actual is None:
            return None
        if actual.get_clave() == clave:
            return actual
        elif clave < actual.get_clave():
            return self.__buscar_nodo(actual.get_izquierda(), clave)
        else:
            return self.__buscar_nodo(actual.get_derecha(), clave)

    def mostrar_padre_y_hermano(self, clave):
        padre = self.padre(clave)  # Obtener el padre del nodo
        if padre is None:
            print(f"El nodo {clave} no tiene padre, es la raíz o no existe.")
            return
        
        print(f"Padre del nodo {clave}: {padre}")
        
        nodo_padre = self.__buscar_nodo(self.__raiz, padre)
        if nodo_padre.get_izquierda() and nodo_padre.get_izquierda().get_clave() != clave:
            hermano = nodo_padre.get_izquierda().get_clave()
        elif nodo_padre.get_derecha() and nodo_padre.get_derecha().get_clave() != clave:
            hermano = nodo_padre.get_derecha().get_clave()
        else:
            hermano = None
        
        if hermano:
            print(f"Hermano del nodo {clave}: {hermano}")
        else:
            print(f"El nodo {clave} no tiene hermano.")
    
    def contar_nodos(self):
        return self.__contar_nodos(self.__raiz)

    def __contar_nodos(self, nodo):
        if nodo is None:
            return 0
        return 1 + self.__contar_nodos(nodo.get_izquierda()) + self.__contar_nodos(nodo.get_derecha())
    
    def sucesores(self, clave):
        inorden_lista = self.inorden()  # Obtener la lista del recorrido inorden
        try:
            indice = inorden_lista.index(clave)
            sucesores = inorden_lista[indice + 1:]  # Tomar los elementos después del nodo
            if sucesores:
                print(f"Sucesores de {clave}: {sucesores}")
            else:
                print(f"El nodo {clave} no tiene sucesores.")
        except ValueError:
            print(f"El nodo {clave} no existe en el árbol.")


# Ejemplo de uso del árbol binario de búsqueda
abb = ArbolBinarioBusqueda()
abb.insertar(50)
abb.insertar(30)
abb.insertar(70)
abb.insertar(20)
abb.insertar(40)
abb.insertar(60)
abb.insertar(80)

# Eliminar el nodo 70
abb.suprimir(70)
abb.mostrar_padre_y_hermano(40)
print("Cantidad de nodos:", abb.contar_nodos())
print("Inorden:", abb.inorden())  # Debería mostrar: [20, 30, 40, 50, 60, 80]
print("Preorden:", abb.preorden())  # Debería mostrar: [50, 30, 20, 40, 60, 80]
print("Altura:", abb.altura())  # Debería ser 3
abb.sucesores(40)