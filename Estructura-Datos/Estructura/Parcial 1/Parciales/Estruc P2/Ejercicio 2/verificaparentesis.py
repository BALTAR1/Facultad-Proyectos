from classPila import pilaEnlazada

def verificar_parentesis(expresion):
    # Creamos una pila vacía para almacenar los paréntesis de apertura
    pila = pilaEnlazada()
    # Recorremos cada caracter de la expresión
    for caracter in expresion:
        # Si encontramos un paréntesis de apertura, lo insertamos en la pila
        if caracter == '(': 
            pila.insertar(caracter)
        # Si encontramos un paréntesis de cierre
        elif caracter == ')':
            # Si la pila está vacía, hay un cierre sin apertura previa
            if pila.vacio():
                return False # Más paréntesis cerrados que abiertos
            # Quitamos el último paréntesis de apertura de la pila
            pila.suprimir()
    # Si la pila está vacía al final, los paréntesis están balanceados
    return pila.vacio()# Si la pila está vacía, están balanceados

# Ejemplo de uso:
exp = "(1+(2*3)-(4/5))"
if verificar_parentesis(exp):
    print("Paréntesis correctos")
else:
    print("Paréntesis incorrectos")