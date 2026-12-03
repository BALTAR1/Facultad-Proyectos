class Celda:
    def __init__(self, xitem=0, xsig=-1):
        self.item = xitem
        self.sig = xsig
    def poner_item(self, x):
        self.item = x
    def obtener_item(self):
        return self.item
    def poner_sig(self, xs):
        self.sig = xs
    def obtener_sig(self):
        return self.sig
    
class ListaEn:
    def __init__(self):
        self.__cab = None
        self.__cant = 0

    def Insertar(self, x, p):
        if p-1 < 0 or p-1 > self.__cant:
            print("Posición inválida")
            return
        nueva_celda = Celda(x)
        if self.__cant==0:
            self.__cant+=1
            nueva_celda.poner_sig(self.__cab)
            self.__cab = nueva_celda
        else:
            self.__cant+=1
            celda_anterior = self.__cab
            for _ in range(1, p - 1):
                celda_anterior = celda_anterior.obtener_sig()
            nueva_celda.poner_sig(celda_anterior.obtener_sig())
            celda_anterior.poner_sig(nueva_celda)

    def suprimir(self, p):
        if p < 1 or p > self.__cant:
            print("Posición inválida")
            return

        if p == 1:
            celda_eliminada = self.__cab
            self.__cab = self.__cab.obtener_sig()
        else:
            celda_anterior = self.__cab
            for _ in range(1, p - 1):
                celda_anterior = celda_anterior.obtener_sig()
            
            celda_eliminada = celda_anterior.obtener_sig()
            celda_anterior.poner_sig(celda_eliminada.obtener_sig())
        
        self.__cant -= 1
        del celda_eliminada

    def recuperar(self, p):
        if p < 1 or p > self.__cant:
            print("Posición inválida")
            return
        if p == 1:
            celda_eliminada = self.__cab
            self.__cab = self.__cab.obtener_sig()
        else:
            celda_anterior = self.__cab
            for _ in range(1, p - 1):
                celda_anterior = celda_anterior.obtener_sig()
            celda_eliminada = celda_anterior.obtener_sig()
            celda_anterior.poner_sig(celda_eliminada.obtener_sig())
        self.__cant -= 1
        x=celda_eliminada.obtener_item()
        del celda_eliminada
        return(x)
    

    def recorrer(self):
        if not self.Vacia():
            celda_actual = self.__cab
            while celda_actual is not None:
                print(celda_actual.obtener_item())
                celda_actual = celda_actual.obtener_sig()
        else:
            print('Lista vacia')

    def buscar(self,x):
        if not self.Vacia():
            encontrado=False
            celda_actual = self.__cab
            while celda_actual is not None:
                if(celda_actual.obtener_item()==x):
                    encontrado=True
                celda_actual = celda_actual.obtener_sig()
            if encontrado==False:
                print('No encontrado')
            else:
                print('Encontrado')

    def Vacia(self):
        if self.__cab==None:
            print('Lista Vacia')
            return(True)
        else:
            print('Lista con Elementos')
            return(False)
        
    def Primero(self):
        return(self.__cab.obtener_item())
    
    def Ultimo(self):
        celda_actual = self.__cab
        while celda_actual.obtener_sig() is not None:
                celda_actual = celda_actual.obtener_sig()
        return(celda_actual.obtener_item())
    
    def Anterior(self,p):
        if 0 < p and p <= self.__cant:
            celda_anterior = self.__cab
            for _ in range(1, p - 1):
                celda_anterior = celda_anterior.obtener_sig()
            return celda_anterior.obtener_item()
        else:
            print('Posicion invalida')

mi_lista = ListaEn()
mi_lista.Insertar(4,1)
mi_lista.Insertar(5,2)
mi_lista.Insertar(6,3)
mi_lista.recorrer()
print('////////////////////')
print(mi_lista.Anterior(2))