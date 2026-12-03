class Nodo:
    def __init__(self, coeficiente, exponente):
        self.coeficiente = coeficiente
        self.exponente = exponente
        self.siguiente = None
class Polinomio:
    def __init__(self):
        # Inicializamos la lista encadenada con la cabeza en None
        self.cabeza = None

    def agregar_termino(self, coeficiente, exponente):
        """Agrega un término a la lista encadenada del polinomio."""
        if coeficiente == 0:
            return  # No agregamos términos con coeficiente 0
        nuevo_nodo = Nodo(coeficiente, exponente)

        # Si la lista está vacía o el exponente del nuevo término es mayor que el de la cabeza
        if not self.cabeza or self.cabeza.exponente < exponente:
            nuevo_nodo.siguiente = self.cabeza
            self.cabeza = nuevo_nodo
        else:
            # Insertamos el nodo en la posición correcta según el exponente
            actual = self.cabeza
            while actual.siguiente and actual.siguiente.exponente > exponente:
                actual = actual.siguiente
            # Si ya existe un término con el mismo exponente, sumamos los coeficientes
            if actual.siguiente and actual.siguiente.exponente == exponente:
                actual.siguiente.coeficiente += coeficiente
                if actual.siguiente.coeficiente == 0:
                    actual.siguiente = actual.siguiente.siguiente  # Eliminamos términos con coef 0
            else:
                nuevo_nodo.siguiente = actual.siguiente
                actual.siguiente = nuevo_nodo

    def mostrar(self):
        """Muestra los términos del polinomio."""
        if not self.cabeza:
            print("0")
            return
        actual = self.cabeza
        polinomio_str = ""
        while actual:
            if actual.exponente == 0:
                polinomio_str += f"{actual.coeficiente}"
            elif actual.exponente == 1:
                polinomio_str += f"{actual.coeficiente}x + "
            else:
                polinomio_str += f"{actual.coeficiente}x^{actual.exponente} + "
            actual = actual.siguiente
        print(polinomio_str.rstrip(" + "))

    def sumar(self, otro_polinomio):
        """Suma dos polinomios y devuelve un nuevo polinomio."""
        resultado = Polinomio()
        actual1 = self.cabeza
        actual2 = otro_polinomio.cabeza

        while actual1 or actual2:
            if actual1 and (not actual2 or actual1.exponente > actual2.exponente):
                resultado.agregar_termino(actual1.coeficiente, actual1.exponente)
                actual1 = actual1.siguiente
            elif actual2 and (not actual1 or actual2.exponente > actual1.exponente):
                resultado.agregar_termino(actual2.coeficiente, actual2.exponente)
                actual2 = actual2.siguiente
            else:
                # Si los exponentes son iguales, sumamos los coeficientes
                suma_coef = actual1.coeficiente + actual2.coeficiente
                if suma_coef != 0:
                    resultado.agregar_termino(suma_coef, actual1.exponente)
                actual1 = actual1.siguiente
                actual2 = actual2.siguiente

        return resultado

    def restar(self, otro_polinomio):
        """Resta otro polinomio y devuelve el resultado."""
        resultado = Polinomio()
        actual1 = self.cabeza
        actual2 = otro_polinomio.cabeza

        while actual1 or actual2:
            if actual1 and (not actual2 or actual1.exponente > actual2.exponente):
                resultado.agregar_termino(actual1.coeficiente, actual1.exponente)
                actual1 = actual1.siguiente
            elif actual2 and (not actual1 or actual2.exponente > actual1.exponente):
                resultado.agregar_termino(-actual2.coeficiente, actual2.exponente)
                actual2 = actual2.siguiente
            else:
                # Si los exponentes son iguales, restamos los coeficientes
                resta_coef = actual1.coeficiente - actual2.coeficiente
                if resta_coef != 0:
                    resultado.agregar_termino(resta_coef, actual1.exponente)
                actual1 = actual1.siguiente
                actual2 = actual2.siguiente

        return resultado

    def multiplicar_escalar(self, escalar):
        """Multiplica el polinomio por un escalar."""
        resultado = Polinomio()
        actual = self.cabeza
        while actual:
            resultado.agregar_termino(actual.coeficiente * escalar, actual.exponente)
            actual = actual.siguiente
        return resultado

# Crear dos polinomios
p1 = Polinomio()
p1.agregar_termino(3, 2)  # 3x^2
p1.agregar_termino(2, 1)  # 2x
p1.agregar_termino(1, 0)  # 1

p2 = Polinomio()
p2.agregar_termino(5, 1)  # 5x
p2.agregar_termino(-2, 0)  # -2

# Mostrar polinomios
print("Polinomio 1:")
p1.mostrar()
print("\nPolinomio 2:")
p2.mostrar()

# Sumar los polinomios
suma = p1.sumar(p2)
print("\nSuma de polinomios:")
suma.mostrar()

# Resta de polinomios
resta = p1.restar(p2)
print("\nResta de polinomios:")
resta.mostrar()

# Multiplicación por un escalar
multiplicado = p1.multiplicar_escalar(2)
print("\nPolinomio 1 multiplicado por 2:")
multiplicado.mostrar()
