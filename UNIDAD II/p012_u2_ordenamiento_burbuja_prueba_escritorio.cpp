#include <iostream>
using namespace std;

const int fijo_n = 5;

// Muestra el arreglo con el formato [a, b, c, d, e]
void mostrarArreglo(int lista_numeros[], int num_n) {
    cout << "[";
    for (int k = 0; k < num_n; k++) {
        cout << lista_numeros[k];
        if (k < num_n - 1) cout << ", ";
    }
    cout << "]";
}

// Intercambia dos elementos del arreglo
void intercambiar(int lista_numeros[], int num_a, int num_b) {
    int num_aux = lista_numeros[num_a];
    lista_numeros[num_a] = lista_numeros[num_b];
    lista_numeros[num_b] = num_aux;
}

// Ordena el arreglo con el método burbuja (muestra cada paso como en la prueba de escritorio)
void ordenarBurbuja(int lista_numeros[], int num_n) {
    for (int i = 0; i < num_n - 1; i++) {
        cout << "\nPasada " << i + 1 << " (cuando i=" << i << ") j varia 0 a " << num_n - 2 - i << endl;

        for (int j = 0; j < num_n - 1 - i; j++) {
            cout << "  j=" << j << ": " << lista_numeros[j] << ">" << lista_numeros[j + 1] << "? ";

            if (lista_numeros[j] > lista_numeros[j + 1]) {
                intercambiar(lista_numeros, j, j + 1);
                cout << "Si, intercambio <-> ";
                mostrarArreglo(lista_numeros, num_n);
                cout << endl;
            } else {
                cout << "No" << endl;
            }
        }

        cout << "  Resultado: ";
        mostrarArreglo(lista_numeros, num_n);
        cout << endl;
    }
}

int main() {
    int lista_numeros[fijo_n] = {64, 25, 12, 22, 11};

    cout << "Numeros originales: ";
    mostrarArreglo(lista_numeros, fijo_n);
    cout << endl;

    ordenarBurbuja(lista_numeros, fijo_n);

    cout << "\nResultado final: ";
    mostrarArreglo(lista_numeros, fijo_n);
    cout << endl;

    return 0;
}