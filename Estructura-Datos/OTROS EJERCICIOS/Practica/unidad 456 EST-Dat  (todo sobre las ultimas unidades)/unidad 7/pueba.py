def lcs(cadena1, cadena2):
    # Inicializar la tabla de memorización con -1
    memo = [[-1 for _ in range(len(cadena2) + 1)] for _ in range(len(cadena1) + 1)]
    
    # Función recursiva con memorización
    def calcular_lcs(i, j):
        # Si llegamos al inicio de alguna cadena, la LCS es 0
        if i == 0 or j == 0:
            return 0

        # Si ya calculamos este caso, devolver el resultado almacenado
        if memo[i][j] != -1:
            return memo[i][j]

        # Si los caracteres coinciden, sumar 1 y continuar con las posiciones anteriores
        if cadena1[i - 1] == cadena2[j - 1]:
            memo[i][j] = 1 + calcular_lcs(i - 1, j - 1)
        else:
            # Si no coinciden, tomar el máximo de las dos opciones
            memo[i][j] = max(calcular_lcs(i - 1, j), calcular_lcs(i, j - 1))

        return memo[i][j]

    # Llamar a la función para toda la longitud de ambas cadenas
    return calcular_lcs(len(cadena1), len(cadena2))
