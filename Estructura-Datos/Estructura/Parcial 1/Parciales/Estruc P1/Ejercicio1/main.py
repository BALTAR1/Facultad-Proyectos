from classPila import Pila

def main():
   max_tope = int(input("Ingrese la capacidad maxima de la pila:"))
   pila = Pila(max_tope=max_tope)

   cantidad = int(input("Cuantos elementos desea insertar?"))
   for i in range(cantidad):
      elemento = input(f"Ingrese el elemento {i + 1}:")
      pila.insertar(elemento)
      if pila.pila_llena():
          print("La pila está llena.")
          break # No se pueden insertar más elementos
      print("\nFin de la prueba.")
      
if __name__ == "__main__":
 main()