def factorial_simulado(n):
    stack = []
    resultado = 1

    # Simulando el proceso recursivo utilizando un stack
    while n > 0:
        stack.append(n)
        n -= 1

    # Resolviendo el stack
    while stack:
        resultado *= stack.pop()

    return resultado

# Ejemplo de uso
numero = 5
resultado = factorial_simulado(numero)
print(f"El factorial de {numero} es: {resultado}")
