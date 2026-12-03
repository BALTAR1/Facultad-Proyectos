class hashingEncadenado:
    __tamano: int
    __tabla: list[list]
    __colisiones: list
    
    def __init__ (self, tamano):
        self.__tamano = tamano
        self.__tabla = []
        self.__colisiones = [None] * tamano