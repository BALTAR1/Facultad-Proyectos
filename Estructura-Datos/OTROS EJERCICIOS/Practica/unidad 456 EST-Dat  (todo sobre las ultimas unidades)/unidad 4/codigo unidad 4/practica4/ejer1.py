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
        return self.raiz.obtener_item() if self.raiz else None
    
    def insertar_raiz(self, item):
        nuevo_nodo = Nodo(item)
        nuevo_nodo.cargar_izq(None)
        nuevo_nodo.cargar_der(None)
        self.raiz = nuevo_nodo
    
    def insertar(self,item, nodo_actual):
        if nodo_actual is None:
            return Nodo(item)
        if item < nodo_actual.obtener_item():
            nodo_actual.izq = self.insertar(item , nodo_actual.obtener_izq())
        else: 
            nodo_actual.der = self.insertar(item, nodo_actual.obtener_der())
        return nodo_actual
    
    def mostrar(self,nodo):
        if nodo != None:
            self.mostrar(nodo.obtener_izq())
            print(nodo.obtener_item(), end=" ")
            self.mostrar(nodo.obtener_der())
    
    def buscar(self, nodo, item):
        if nodo is None:
            return False
        if nodo.obtener_item == item:
            return True
        elif item < nodo.obtener_item():
            return self.buscar(nodo.obtener_izq(),item)
        else:
            return self.buscar(nodo.obtener_der(),item)



def main():
        arbol = Arbol()
        while True:
            print("\n1- Insertar un elemento en el árbol")
            print("2- Mostrar el árbol (en orden)")
            print("3- mostrar Raiz")
            print("4- buscar elemento")
            print("0- Salir")
            op = int(input("Opción: "))

            if op == 1:
                elem = int(input("Ingrese un elemento: "))
                if arbol.vacio():
                    arbol.insertar_raiz(elem)
                else:
                    arbol.insertar(elem, arbol.obtener_raiz())
            
            elif op == 2:
                print("Elementos del árbol en orden:")
                arbol.mostrar(arbol.obtener_raiz())
            
            elif op == 3:
                print("Raiz:", arbol.mostrar_raiz())
            
            elif op == 4:
                elem = int(input("ingrese un elemento a buscar"))
                encontrado = arbol.buscar(arbol.obtener_raiz(),elem)
                print("Elemento encontrado" if encontrado else "Elemento no encontrado")
            
            elif op == 0:
                break

if __name__=='__main__':
    main()