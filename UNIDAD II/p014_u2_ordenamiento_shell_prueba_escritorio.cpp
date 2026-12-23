// [CORREGIDO] habia una 't' suelta despues de la ultima llave (no compilaba)
#include <iostream>
using namespace std;

// Muestra el arreglo en pantalla
void mostrarArreglo(int lista_arr[], int num_n) {
    for (int i = 0; i < num_n; i++) {
        cout << lista_arr[i] << " ";
    }
    cout << endl;
}

// Ordena el arreglo con el método Shell (inserción con incremento)
void ordenacionShell(int lista_arr[], int num_n) {
    int num_paso = 1;

    for (int num_gap = num_n / 2; num_gap > 0; num_gap /= 2) {
        cout << "\n--- Incremento (gap) = " << num_gap << " ---" << endl;

        for (int i = num_gap; i < num_n; i++) {
            int num_temp = lista_arr[i];
            int j = i;

            while (j >= num_gap && lista_arr[j - num_gap] > num_temp) {
                lista_arr[j] = lista_arr[j - num_gap];   // desplaza
                j -= num_gap;
            }
            lista_arr[j] = num_temp;               // inserta

            cout << "Paso " << num_paso++ << " (i = " << i << "): ";
            mostrarArreglo(lista_arr, num_n);
        }
    }
}

int main() {
    int lista_arr[] = {64, 25, 12, 22, 11};
    int num_n = sizeof(lista_arr) / sizeof(lista_arr[0]);

    cout << "Arreglo original: ";
    mostrarArreglo(lista_arr, num_n);

    ordenacionShell(lista_arr, num_n);

    cout << "\nArreglo ordenado: ";
    mostrarArreglo(lista_arr, num_n);

    return 0;
}
