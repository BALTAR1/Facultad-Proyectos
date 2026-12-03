class Nodo:
    def __init__(self, clave):
        self.__clave = clave
        self.__hijo_izquierdo = None
        self.__hijo_derecho = None
        self.__balance = 0

class ArbolBalanceado:
    def insertar(self, raiz, clave, altura):
        if raiz is None:
            raiz = Nodo(clave)
            altura[0] = 1
            return raiz
        elif clave < raiz.__clave:
            raiz.__hijo_izquierdo = self.insertar(raiz.__hijo_izquierdo, clave, altura)
            if altura[0]:
                if raiz.__balance == 1:
                    raiz.__balance = 0
                    altura[0] = 0
                elif raiz.__balance == 0:
                    raiz.__balance = -1
                elif raiz.__balance == -1:
                    if raiz.__hijo_izquierdo.__balance == -1:
                        nuevo_raiz = raiz.__hijo_izquierdo
                        raiz.__hijo_izquierdo = nuevo_raiz.__hijo_derecho
                        nuevo_raiz.__hijo_derecho = raiz
                        raiz.__balance = 0
                        raiz = nuevo_raiz
                    else:
                        nuevo_raiz = raiz.__hijo_izquierdo.__hijo_derecho
                        raiz.__hijo_izquierdo.__hijo_derecho = nuevo_raiz.__hijo_izquierdo
                        nuevo_raiz.__hijo_izquierdo = raiz.__hijo_izquierdo
                        raiz.__hijo_izquierdo = nuevo_raiz.__hijo_derecho
                        nuevo_raiz.__hijo_derecho = raiz
                        if nuevo_raiz.__balance == -1:
                            raiz.__balance = 1
                        else:
                            raiz.__balance = 0
                        if nuevo_raiz.__balance == 1:
                            raiz.__hijo_izquierdo.__balance = -1
                        else:
                            raiz.__hijo_izquierdo.__balance = 0
                        raiz = nuevo_raiz
                    raiz.__balance = 0
                    altura[0] = 0
        elif clave > raiz.__clave:
            raiz.__hijo_derecho = self.insertar(raiz.__hijo_derecho, clave, altura)
            if altura[0]:
                if raiz.__balance == -1:
                    raiz.__balance = 0
                    altura[0] = 0
                elif raiz.__balance == 0:
                    raiz.__balance = 1
                elif raiz.__balance == 1:
                    if raiz.__hijo_derecho.__balance == 1:
                        nuevo_raiz = raiz.__hijo_derecho
                        raiz.__hijo_derecho = nuevo_raiz.__hijo_izquierdo
                        nuevo_raiz.__hijo_izquierdo = raiz
                        raiz.__balance = 0
                        raiz = nuevo_raiz
                    else:
                        nuevo_raiz = raiz.__hijo_derecho.__hijo_izquierdo
                        raiz.__hijo_derecho.__hijo_izquierdo = nuevo_raiz.__hijo_derecho
                        nuevo_raiz.__hijo_derecho = raiz.__hijo_derecho
                        raiz.__hijo_derecho = nuevo_raiz.__hijo_izquierdo
                        nuevo_raiz.__hijo_izquierdo = raiz
                        if nuevo_raiz.__balance == 1:
                            raiz.__balance = -1
                        else:
                            raiz.__balance = 0
                        if nuevo_raiz.__balance == -1:
                            raiz.__hijo_derecho.__balance = 1
                        else:
                            raiz.__hijo_derecho.__balance = 0
                        raiz = nuevo_raiz
                    raiz.__balance = 0
                    altura[0] = 0
        return raiz