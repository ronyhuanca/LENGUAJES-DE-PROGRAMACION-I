#include <iostream>
using namespace std;

int num_contador = 0; // numero de particion

void mostrar(int lista_datos[], int num_n) {
    cout << "[";
    for (int k = 0; k < num_n; k++) {
        cout << lista_datos[k];
        if (k < num_n - 1) cout << ",";
    }
    cout << "]";
}

void intercambiar(int &dato_a, int &dato_b) {
    int num_aux = dato_a;
    dato_a = dato_b;
    dato_b = num_aux;
}

// Particion (Lomuto): el pivote es el ultimo elemento del tramo
int particion(int lista_datos[], int num_n, int num_inicio, int num_fin) {
    num_contador++;
    int num_pivote = lista_datos[num_fin];
    int i = num_inicio - 1;

    cout << "\nParticion " << num_contador << ": tramo [" << num_inicio << ".." << num_fin
         << "], pivote = " << num_pivote << ", i = " << i << endl;

    for (int j = num_inicio; j < num_fin; j++) {
        cout << "   j = " << j << " : " << lista_datos[j] << " <= " << num_pivote << "? ";
        if (lista_datos[j] <= num_pivote) {
            i++;
            intercambiar(lista_datos[i], lista_datos[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }

    int num_p = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << num_p
         << ", intercambio datos[" << num_p << "] <-> datos[" << num_fin << "]" << endl;
    cout << "   " << lista_datos[num_p] << " <-> " << lista_datos[num_fin] << endl;
    intercambiar(lista_datos[num_p], lista_datos[num_fin]);

    cout << "   Resultado : ";
    mostrar(lista_datos, num_n);
    cout << endl;

    return num_p;
}

void quickSort(int lista_datos[], int num_n, int num_inicio, int num_fin) {
    if (num_inicio < num_fin) {
        int num_p = particion(lista_datos, num_n, num_inicio, num_fin);
        quickSort(lista_datos, num_n, num_inicio, num_p - 1);  // sublista izquierda
        quickSort(lista_datos, num_n, num_p + 1, num_fin);     // sublista derecha
    }
}

int main() {
    int lista_datos[] = {64, 25, 12, 22, 11};
    int num_n = sizeof(lista_datos) / sizeof(lista_datos[0]);

    cout << "Arreglo original: ";
    mostrar(lista_datos, num_n);
    cout << endl;

    quickSort(lista_datos, num_n, 0, num_n - 1);

    cout << "\nArreglo ordenado: ";
    mostrar(lista_datos, num_n);
    cout << endl;

    return 0;
}