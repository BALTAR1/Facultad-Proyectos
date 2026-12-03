from Nodo import nodo

class colaImpresion:
    def __init__(self):
        self.cant = 0
        self.pr = None
        self.ul = None
        
    def vacia(self):
        return self.cant == 0
    
    def insertar(self,x):
        dato = nodo(x)
        if self.vacia():
            self.pr = None
            self.ul = None
        else:
            self.ul.siguiente = dato
            self.ul = dato
        self.cant += 1
        return x
    
    def suprimir(self):
        if self.vacia():
            print('La cola esta vacia')
            return 0
        else:
            x = self.pr.item
            if self.pr.siguiente is None:
                self.pr = None
                self.ul = None
            else:
                self.pr = self.pr.siguiente
            self.cant -= 1
            return x
        
    def recuperar(self):
        return self.pr
    
    def recorrer(self):
        aux = self.pr
        while aux is not None:
            print(aux.item)
            aux = aux.siguiente
            