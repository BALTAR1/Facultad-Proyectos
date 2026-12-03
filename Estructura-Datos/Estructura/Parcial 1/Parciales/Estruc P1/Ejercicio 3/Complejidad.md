### Complejidad de `insertar_elemento()` en TAD Lista Secuencial Ordenada

- **Buscar la posición de inserción:**  
  Recorre la lista desde el inicio hasta encontrar el primer elemento mayor al que se quiere insertar (en el peor caso, recorre toda la lista).  
  **T(n)₁ = O(n)**

- **Desplazar elementos a la derecha:**  
  Si se inserta al principio, se deben mover todos los elementos una posición a la derecha (peor caso: n movimientos).  
  **T(n)₂ = O(n)**

- **Insertar el elemento:**  
  Es una operación O(1) (asignación).

**Por lo tanto, la complejidad total en el peor caso es:**  
**T(n) = O(n)**

**Orden de complejidad:**  
**Lineal, O(n)**



¿Qué es Markdown?(.md)
Markdown es un lenguaje de marcado ligero, muy usado para escribir documentos de texto que luego se pueden ver con formato (negrita, títulos, listas, links, imágenes, etc.).
Los archivos .md son comunes en GitHub, por ejemplo, el famoso README.md que suele aparecer en la raíz de los repositorios.