import numpy as np
import random

class Sudoku:
    __matriz: np.ndarray

    def __init__(self):
        self.__matriz = np.zeros((9, 9), dtype=int)
        # Peor caso: O(n^2) para inicializar la matriz (asignación de n^2 celdas).
    
    def getMatriz(self):
        return self.__matriz
        # Peor caso: O(1) (operación de retorno constante)

#CREACION DEL SUDOKU

    def crearMatriz(self):
        self.__matriz[:,:] = 0
        self.rellenar(0,0)
        # Peor caso: dominado por el backtracking en rellenar -> exponencial.
    
    def generarSudoku(self, vacios=55):
        if vacios < 0 or vacios > 80:
            raise ValueError("La cantidad de vacios debe estar entre 0 y 80")
        self.crearMatriz()
        posicion = random.sample(range(81), vacios)
        for i in posicion:
            fila = i // 9
            columna = i % 9
            self.__matriz[fila, columna] = 0
        return self.__matriz
        # Peor caso: crearMatriz() domina (exponencial por rellenar).

    def rellenar(self, fila, columna):
        if fila == 9:
            return True
        nuevaFila = fila + (columna + 1) // 9
        nuevaColumna = (columna + 1) % 9
        nums = list(range(1, 10))
        random.shuffle(nums)
        for numero in nums:
            if self.validarNumero(fila, columna, numero):
                self.__matriz[fila, columna] = numero
                if self.rellenar(nuevaFila, nuevaColumna):
                    return True
                self.__matriz[fila, columna] = 0
        return False
        # Peor caso: Backtracking exponencial. Sea N = n^2 el número de celdas (n=9):
      
    def validarNumero(self, fila, columna, numero):
        if np.any(self.__matriz[fila, :] == numero):
            return False
        if np.any(self.__matriz[:, columna] == numero):
            return False
        inicioFila = (fila // 3) * 3
        inicioColumna = (columna // 3) * 3
        if np.any(self.__matriz[inicioFila:inicioFila+3, inicioColumna:inicioColumna+3] == numero):
            return False
        return True
        # Peor caso: O(n) donde n es tamaño de la fila/columna (n=9).
      
#RESOLUCION DEL SUDOKU
    def resolverSudoku(self,fila=0,columna=0):
        if fila == 8 and columna == 9:
            return True
        if columna == 9:
            fila += 1
            columna = 0
        if self.__matriz[fila][columna] != 0:
            return self.resolverSudoku(fila, columna + 1)
        for num in range(1, 10):
            if self.validarNumero(fila, columna, num):
                self.__matriz[fila][columna] = num
                if self.resolverSudoku(fila, columna + 1):
                    return True
            self.__matriz[fila][columna] = 0
        return False
        # Peor caso: Backtracking exponencial similar a rellenar.
       
if __name__ == "__main__":
    s = Sudoku()
    puzzle = s.generarSudoku(vacios=55)
    print(puzzle)
    s.resolverSudoku()
    print(s.getMatriz())