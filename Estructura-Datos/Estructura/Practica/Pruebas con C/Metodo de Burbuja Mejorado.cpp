#include <iostream>
using namespace std;

const int n = 10;

// Función para cargar el arreglo con datos del usuario
void carga_arreglo(int xA[n]) {
    for (int i = 0; i < n; ++i) {
        cout << "Ingrese el elemento " << i << ": ";
        cin >> xA[i];
    }
}

// Función para ordenar el arreglo usando el método burbuja mejorado
void Ordena_Burbuja_Mejorado(int xA[n]) {
    int k, aux, cota;
    cota = n - 1;
    k = 1;
    
    while (k != -1) {
        k = -1;
        for (int i = 0; i < cota; ++i) {
            if (xA[i] > xA[i + 1]) {
                aux = xA[i];
                xA[i] = xA[i + 1];
                xA[i + 1] = aux;
                k = i;
            }
        }
        cota = k;
    }
}

// Función para mostrar los elementos del arreglo
void muestra_arreglo(int xA[n]) {
    for (int i = 0; i < n; ++i) {
        cout << xA[i] << " ";
    }
    cout << endl;
}

// Función principal
int main() {
    int A[n];
    carga_arreglo(A);
    Ordena_Burbuja_Mejorado(A);
    muestra_arreglo(A);
    return 0;
}
