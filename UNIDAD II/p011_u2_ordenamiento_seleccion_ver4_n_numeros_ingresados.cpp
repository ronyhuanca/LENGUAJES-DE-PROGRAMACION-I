#include <iostream>

using namespace std;

int main() {
    int num_n;
	int lista_arr[100];
    cout << "Cuantos numeros quieres ordenar:  ";
    cin >> num_n;

    cout << "Ingresa los numeros:\n";
    for (int i = 0; i < num_n; i++) {
        cout << "Numero " << i + 1 << ": ";
        cin >> lista_arr[i];
    }
    for (int i = 0; i < num_n - 1; i++) {
        int num_pos_menor = i;

        for (int j = i + 1; j < num_n; j++) {
            if (lista_arr[j] < lista_arr[num_pos_menor]) {
                num_pos_menor = j;
            }
        }

        if (num_pos_menor != i) {
            int num_aux = lista_arr[i];
            lista_arr[i] = lista_arr[num_pos_menor];
            lista_arr[num_pos_menor] = num_aux;
        }
    }
    cout << "\nEl arreglo ordenado es: ";
    for (int i = 0; i < num_n; i++) {
        cout << lista_arr[i] << " ";
    }
    return 0;
}