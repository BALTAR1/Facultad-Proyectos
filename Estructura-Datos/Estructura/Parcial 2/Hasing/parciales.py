#-------Ejercicio 3----------- Manejo de colisiones con direccionamiento abierto 
# Item A Objeto de datos
import numpy as np
class tablaHash:
    __tabla: np.ndarray

    def __init__(self,N):
        self.__tabla= np.empty(N//0.7,dtype=object)
    # T(n) = M -> O(M)
#Item B Implemente la operacion insertar_clave teniendo en cuanta la secuencia de prueba lineal(los comentarios al lado son para el tiem c)
    def insertar(self,clave):
        posicion= clave % len(self.__tabla)     #2
        contador=0                              #1
        while self.__tabla[posicion] != None and contador < len(self.__tabla): # 4N + 4
            contador+=1                          #2N
            posicion = (posicion+1) % len(self.__tabla) #3N
        if contador == len(self.__tabla): #1
            print("ERROR! La tabla esta llena") # 1 (menor que el T en else)
        else:
            self.__tabla[posicion]= clave   # 2 (tomamos el 2, no el 1 de arriba)
    # T(n) = M -> O(M)           
# Item C
# T= 9N +10 -> T e O(N); complejidad lineal

  # ------------------ Métodos solicitados para el parcial ------------------
  #Elija y codifique una funcion hash conveniente - Tiempo: O(1) (una operación módulo y retorno).
def hashing_conveniente(self, valor: int) -> int:
  return self.hashing(valor)
  #Objeto de datos 
def crear_registro_patente(self, numero: int, propietario: str, infraccion: str) -> dict:
    return {
        "patente": numero,
        "propietario": propietario,
        "infraccion": infraccion
    }
# T(n) = 1 -> O(1)
#Especifique e implemente la operación buscar_clave().
def buscar_clave(self, clave: int):
    indice_inicial = self.hashing(clave)
    indice = indice_inicial
    if self.__tabla[indice] is None:
        return None
    while True:
        celda = self.__tabla[indice]
        if celda is None:
            return None
        if isinstance(celda, dict):
            if celda.get("patente") == clave:
                return celda
        else:
            if celda == clave:
                return celda
            if hasattr(celda, "patente") and getattr(celda, "patente") == clave:
                return celda
        indice = (indice + 1) % self.__tamaño
        if indice == indice_inicial:
            return None
# T(n) = M -> O(M)
