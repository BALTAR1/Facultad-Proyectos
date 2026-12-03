class Nodo:
    # 1er paso: Creamos el Constructor del Nodo
    def __init__(self, valor=None):
        self.__valor = valor
        self.__izquierda = None
        self.__derecha = None
    # 2do paso: Creamos los metodos para obtener los atributos privados
    def get_valor(self):
        return self.__valor
    def get_izquierda(self):
        return self.__izquierda
    def get_derecha(self):
        return self.__derecha
    # 3er paso: Creamos los metodos para cargar los nodos
    def cargar_valor(self, valor):
        self.__valor = valor
    def cargar_izquierda(self, valor):
        self.__izquierda = valor
        return self.__izquierda
    def cargar_derecha(self, valor):
        self.__derecha = valor
        return self.__derecha

class ArbolBinarioBusqueda:
    # 1er paso del ABB: Creamos el constructor con el parametro raiz establecido en None
    def __init__(self, raiz=None):
        self.__raiz = raiz
    
    # 2do paso del ABB: Creamos el metodo Vacio
    def vacio(self):
        if self.__raiz is None:
            return True
        
    # 3er paso del ABB: Creamos el metodo para obtener la Raiz
    def obtener_raiz(self):
        return self.__raiz
    
    # 4to paso del ABB: Creamos el metodo para mostrar la Raiz
    def mostrar_raiz(self):
        if self.vacio():
            print("La raiz no existe")
        else:
            raiz = self.__raiz.get_valor()
        return raiz
    
    # 5to paso del ABB: Creamos el metodo para insertar la Raiz
    def insertar_raiz(self, x):
        nodo_nuevo = Nodo(x)
        nodo_nuevo.cargar_izquierda(None)
        nodo_nuevo.cargar_derecha(None)
        #Como la raiz esta vacia le asignamos su nuevo valor
        self.__raiz = nodo_nuevo

    # 6to paso del ABB: Creamos el metodo Insertar para los nodos
    def insertar(self, x, nodo):
        #Verificamos si la clave z < que la raiz
        if x < nodo.get_valor():
            #Si no hay nada en el lado izquierdo del arbol, se le asigna el nuevo valor x
            if nodo.get_izquierda() is None:
                nodo.cargar_izquierda(Nodo(x))
            else:
                #Caso contrario, se llama recursivamente al metodo con el valor anterior asignado
                #para colocar abajo el nuevo x
                self.insertar(x, nodo.get_izquierda())
        else:
            #Como la clave z > x entonces nos vamos por el lado derecho
            if nodo.get_derecha() is None:
                nodo.cargar_derecha(Nodo(x))
            else:
                self.insertar(x, nodo.get_derecha())
    
    # 7mo paso del ABB: Creamos el metodo para mostrar el Arbol, esta en Inorden
    def mostrar(self, nodo):
        #Verifivamos si la raiz esta vacia
        if nodo is not None:
            #Muestra los nodos del lado Izquierdo
            self.mostrar(nodo.get_izquierda())
            #Muestra la Raiz
            print(nodo.get_valor())
            #Muestra los nodos del lado Derecho
            self.mostrar(nodo.get_derecha())
    
    # 9no paso del ABB: Creamos el segundo metodo para buscar el elemento
    def _buscar(self, x, nodo):
        #Verificamos si el arbol esta vacio
        if self.vacio():
            print("El arbol esta vacio")
        #Verificamos si el valor que buscamos no es la raiz del arbol
        if x == nodo.get_valor():
            return True
        #Verificamos si la clave z < x para determinar por que lado se realizara la busqueda
        elif x < nodo.get_valor():
            return self._buscar(x, nodo.get_izquierda())
        else:
            return self._buscar(x, nodo.get_derecha())
    
    # 10mo paso del ABB: Creamos el metodo para definir la Altura
    def altura(self, nodo):
        if nodo is None:
            return 0
        else:
            return 1 + max(self.altura(nodo.get_izquierda()), self.altura(nodo.get_derecha()))
    
    # 11avo paso del ABB: Creamos el metodo para determinar el nivel del elemento
    def nivel(self, x):
        # 1 representa el nivel inicial
        return self._nivel(x, self.__raiz, 1)
    
    # 12avo paso del ABB: Creamos el segundo metodo para determinar el nivel del elemento
    def _nivel(self, x, nodo, nivel):
        if nodo is None:
            return -1
        if x == nodo.get_valor():
            return nivel
        elif x < nodo.get_valor():
            return self._nivel(x, nodo.get_izquierda(), nivel + 1)
        else:
            return self._nivel(x, nodo.get_derecha(), nivel + 1)
        
    # 13avo paso del ABB: Creamos el metodo para contar los nodos del arbol 
    def contar_nodos(self, nodo):
        if nodo is None:
            return 0
        else:
            return 1 + self.contar_nodos(nodo.get_izquierda()) + self.contar_nodos(nodo.get_derecha())

    def get_raiz(self):
        return self.__raiz

    def set_raiz(self, raiz):
        self.__raiz = raiz


def main():
    arbol = ArbolBinarioBusqueda()
    while True:
        print("1-Insertar un elemento en el árbol")
        print("2-Mostrar el árbol")
        print("3-Mostrar Raiz")
        print("5-Suprimir")
        print("6-Buscar")
        print("7-Altura")
        print("8-Nivel de un nodo")
        print("9-Contar Nodos")
        print("0-Salir")
        opcion = int(input("Opción: ")) 

        if opcion == 1:
            elem = int(input("Ingrese un elemento: "))
            if arbol.vacio():
                arbol.insertar_raiz(elem)
            else:
                arbol.insertar(elem, arbol.obtener_raiz())
            print("\n")

        elif opcion == 2:
            arbol.mostrar(arbol.obtener_raiz())
            print("\n")

        elif opcion == 3:
            print("RAIZ = ", arbol.mostrar_raiz())
            print("\n")

        elif opcion == 5:
            # No se implementó la función de suprimir
            pass

        elif opcion == 6:
            ele = int(input("Ingrese elemento a buscar: "))
            if arbol._buscar(ele):
                print("Lo encontré")
            else:
                print("No lo encontré")
            print("\n")

        elif opcion == 7:
            print("Altura del árbol:", arbol.altura(arbol.obtener_raiz()))
            print("\n")

        elif opcion == 8:
            ele = int(input("Ingrese elemento para saber su nivel: "))
            print("Nivel del nodo:", arbol.nivel(ele))
            print("\n")

        elif opcion == 9:
            print("Cantidad de nodos:", arbol.contar_nodos(arbol.obtener_raiz()))
            print("\n")

        elif opcion == 0:
            break
        else:
            print("Opción inválida")
            print("\n")

if __name__ == "__main__":
    main()