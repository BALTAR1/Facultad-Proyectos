class Nodo:
    def __init__(self, item):
        self.item = item
        self.izq = None
        self.der = None

    def obtener_item(self):
        return self.item

    def cargar_item(self, xitem):
        self.item = xitem

    def cargar_izq(self, nodo):
        self.izq = nodo
        return self.izq

    def obtener_izq(self):
        return self.izq

    def cargar_der(self, nodo):
        self.der = nodo
        return self.der

    def obtener_der(self):
        return self.der


class Arbol:
    def __init__(self, raiz= None):
        self.raiz = raiz

    def vacio(self):
        return self.raiz is None

    def obtener_raiz(self):
        return self.raiz

    def mostrar_raiz(self):
        if self.raiz:
            return self.raiz.obtener_item()  
        else:
            return None

    def insertar_raiz(self, item):
        nuevo_nodo = Nodo(item)
        nuevo_nodo.cargar_izq(None)
        nuevo_nodo.cargar_der(None)
        self.raiz = nuevo_nodo

    def insertar(self, item, nodo_actual):
        if nodo_actual is None:
            return Nodo(item)
        if item < nodo_actual.obtener_item():
            nodo_actual.izq = self.insertar(item, nodo_actual.obtener_izq())
        else:
            nodo_actual.der = self.insertar(item, nodo_actual.obtener_der())
        return nodo_actual

    def mostrar(self, nodo):  #A R B
        if nodo != None:
            self.mostrar(nodo.obtener_izq())
            print(nodo.obtener_item(), end=" ")
            self.mostrar(nodo.obtener_der())

    def buscar(self, nodo, item):
        if nodo is None:
            return None  # Cambiado de False a None
        if nodo.obtener_item() == item:
            return nodo
        elif item < nodo.obtener_item():
            return self.buscar(nodo.obtener_izq(), item)
        else:
            return self.buscar(nodo.obtener_der(), item)

    def altura(self, nodo):
        if nodo is None:
            return -1
        izq_altura = self.altura(nodo.obtener_izq())
        der_altura = self.altura(nodo.obtener_der())
        return 1 + max(izq_altura, der_altura)

    def contar_nodos(self, nodo): 
        if nodo is None:
            return 0
        return 1 + self.contar_nodos(nodo.obtener_izq()) + self.contar_nodos(nodo.obtener_der())
    
    def es_descendiente_directo(self, clave1, clave2):
        nodo_padre = self.buscar(self.raiz, clave1)
        if nodo_padre:
            if (nodo_padre.obtener_izq() and nodo_padre.obtener_izq().obtener_item() == clave2) or \
               (nodo_padre.obtener_der() and nodo_padre.obtener_der().obtener_item() == clave2):
                return True
        return False
    #En el mejor caso (árbol balanceado), el tiempo de búsqueda es O(log n), y la verificación del hijo es O(1), así que el total es O(log n).
    #En el peor caso (árbol completamente desbalanceado), la búsqueda podría recorrer todos los nodos, así que sería O(n).
  

    def eliminar(self, item, nodo=None):
        if nodo is None:
            nodo = self.raiz
        
        if nodo is None:
            return None  # Árbol vacío o nodo no encontrado

        if item < nodo.obtener_item():
            nodo.izq = self.eliminar(item, nodo.obtener_izq())
        elif item > nodo.obtener_item():
            nodo.der = self.eliminar(item, nodo.obtener_der())
        else:
            # Nodo encontrado
            if nodo.izq is None:
                return nodo.der
            elif nodo.der is None:
                return nodo.izq
            
            # Nodo con dos hijos: obtener el mínimo del subárbol derecho
            temp = self.obtener_minimo(nodo.der)
            nodo.item = temp.item
            nodo.der = self.eliminar(temp.item, nodo.der)

        return nodo

    # Obtiene el nodo con el valor mínimo en el árbol
    def obtener_minimo(self, nodo):
        while nodo.izq != None:
            nodo = nodo.izq
        return nodo

    # Operación para obtener el nivel de un nodo con clave específica
    def nivel(self, nodo, item, nivel_actual=0):
        if nodo is None:
            return -1  # Nodo no encontrado
        if nodo.obtener_item() == item:
            return nivel_actual
        elif item < nodo.obtener_item():
            return self.nivel(nodo.obtener_izq(), item, nivel_actual + 1)
        else:
            return self.nivel(nodo.obtener_der(), item, nivel_actual + 1)

    # Operación para verificar si un nodo es hoja
    def es_hoja(self, nodo):
        return nodo.izq is None and nodo.der is None

    # Recorrido en preorden
    def preorden(self, nodo):
        if nodo:
            print(nodo.obtener_item(), end=" ")
            self.preorden(nodo.obtener_izq())
            self.preorden(nodo.obtener_der())

    # Recorrido en postorden
    def postorden(self, nodo):
        if nodo:
            self.postorden(nodo.obtener_izq())
            self.postorden(nodo.obtener_der())
            print(nodo.obtener_item(), end=" ")
    

# Ejemplo de uso en main()
def main():
    arbol = Arbol()
    while True:
        print("\n1- Insertar un elemento en el árbol")
        print("2- Mostrar el árbol (en orden)")
        print("3- Mostrar raíz")
        print("4- Buscar un elemento")
        print("5- Altura del árbol")
        print("6- Contar nodos")
        print("7- Verificar descendiente directo")
        print("8- Eliminar un elemento")
        print("9- Obtener nivel de un elemento")
        print("10- Verificar si es hoja")
        print("11- Recorrido en preorden")
        print("12- Recorrido en postorden")
        print("0- Salir")
        op = int(input("Opción: "))
        
        if op == 1: #INSERTAR
            elem = int(input("Ingrese un elemento: "))
            if arbol.vacio():
                arbol.insertar_raiz(elem)
            else:
                arbol.insertar(elem, arbol.obtener_raiz())
        
        elif op == 2: # EN ORDEN
            print("Elementos del árbol en orden:")
            arbol.inorden(arbol.obtener_raiz())
        
        elif op == 3:  #OBETENER RAIZ
            print("Raíz del árbol:", arbol.mostrar_raiz())
        
        elif op == 4: # BUSCAR ELEMENTO
            elem = int(input("Ingrese el elemento a buscar: "))
            encontrado = arbol.buscar(arbol.obtener_raiz(), elem)
            if encontrado:
                print("Elemento encontrado")
            else:
                print("Elemento no encontrado")    
        
        elif op == 5: # ALTURA
            altura = arbol.altura(arbol.obtener_raiz())
            print("Altura del árbol:", altura)
        
        elif op == 6: #CONTAR NODOS
            total_nodos = arbol.contar_nodos(arbol.obtener_raiz())
            print("Número de nodos en el árbol:", total_nodos)
        
        elif op == 7: # DESCENDIENTE DIRECTO
            clave1 = int(input("Ingrese la primera clave: "))
            clave2 = int(input("Ingrese la segunda clave: "))
            if arbol.es_descendiente_directo(clave1, clave2):
                print("La segunda clave es descendiente directo de la primera clave.")
            else:
                print("La segunda clave NO es descendiente directo de la primera clave.")    
        
        elif op == 8: # ELIMINAR ELEMENTO
            elem = int(input("Ingrese el elemento a eliminar: "))
            arbol.raiz = arbol.eliminar(elem, arbol.obtener_raiz())
        
        elif op == 9: # NIVEL DE UN ELEMENTO
            elem = int(input("Ingrese el elemento para obtener su nivel: "))
            nivel = arbol.nivel(arbol.obtener_raiz(), elem)
            if nivel != -1:
                print(f"Nivel del elemento {elem}: {nivel}")
            else:
                print("Elemento no encontrado")
        
        elif op == 10:  #HOJA
            elem = int(input("Ingrese el elemento para verificar si es hoja: "))
            nodo = arbol.buscar(arbol.obtener_raiz(), elem)
            if nodo and arbol.es_hoja(nodo):
                print(f"El elemento {elem} es una hoja")
            else:
                print(f"El elemento {elem} NO es una hoja o no existe")
        
        elif op == 11: #PREORDEN
            print("Recorrido en preorden:")
            arbol.preorden(arbol.obtener_raiz())
        elif op == 12: # POSTORDEN
            print("Recorrido en postorden:")
            arbol.postorden(arbol.obtener_raiz())
        elif op == 0:
            break
if __name__ == "__main__":
    main()
