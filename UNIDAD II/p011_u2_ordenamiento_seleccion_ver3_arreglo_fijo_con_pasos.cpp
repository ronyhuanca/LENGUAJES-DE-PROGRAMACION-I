#include <iostream>

using namespace std;

int main() {
    int lista_arr[] = {8, 3, 6, 2, 5};
    int num_n = sizeof(lista_arr) / sizeof(lista_arr[0]);

    cout << "ORDENAMIENTO POR SELECCION (SELECTION SORT) " << endl;
    cout << "Arreglo original: ";
    for (int i = 0; i < num_n; i++) {
        cout << lista_arr[i] << " ";
    }

    for (int i = 0; i < num_n - 1; i++) {
        int num_min_index = i;
        for (int j = i + 1; j < num_n; j++) {
            if (lista_arr[j] < lista_arr[num_min_index]) {
                num_min_index = j;
            }
        }

        if (num_min_index != i) {
            int num_aux = lista_arr[i];
            lista_arr[i] = lista_arr[num_min_index];
            lista_arr[num_min_index] = num_aux;
        }

        cout << "\nPaso " << (i + 1) << ": ";
        for (int k = 0; k < num_n; k++) {
            cout << lista_arr[k] << " ";
        }
        cout << endl;
    }

    cout << "Arreglo ordenado: ";
    for (int i = 0; i < num_n; i++) {
        cout << lista_arr[i] << " ";
    }
    cout << endl;

    return 0;
}