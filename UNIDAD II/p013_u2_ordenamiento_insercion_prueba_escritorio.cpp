#include <iostream>
using namespace std;

// Muestra el arreglo
void imprimirArreglo(int lista_arr[], int num_n) {
    for (int i = 0; i < num_n; i++)
        cout << lista_arr[i] << " ";
    cout << endl;
}

// Ordenación por inserción con prueba de escritorio
void ordenacionInsercion(int lista_arr[], int num_n) {
    int num_total_desplazamientos = 0;

    for (int i = 1; i < num_n; i++) {
        int num_clave = lista_arr[i];
        int j = i - 1;
        int num_paso = 1;

        cout << "PASADA " << i << ": i = " << i
             << ", clave = " << num_clave << ", j = " << j << endl;

        // Desplaza los elementos mayores que la clave
        while (j >= 0 && lista_arr[j] > num_clave) {
            cout << "  Paso " << num_paso << ": j = " << j << " -> "
                 << lista_arr[j] << " > " << num_clave << " (verdadero) -> arr["
                 << j + 1 << "] = arr[" << j << "] -> ";
            lista_arr[j + 1] = lista_arr[j];
            j--;
            num_paso++;
            num_total_desplazamientos++;
            imprimirArreglo(lista_arr, num_n);
        }

        // Motivo por el que terminó el while
        if (j >= 0)
            cout << "  Paso " << num_paso << ": j = " << j << " -> "
                 << lista_arr[j] << " > " << num_clave << " (falso) -> sale del while" << endl;
        else
            cout << "  Paso " << num_paso << ": j = -1 -> sale del while" << endl;

        // Inserta la clave en su posición
        lista_arr[j + 1] = num_clave;
        cout << "  Insercion: arr[" << j + 1 << "] = " << num_clave << endl;
        cout << "  Resultado: ";
        imprimirArreglo(lista_arr, num_n);
        cout << endl;
    }

    cout << "Total de desplazamientos: " << num_total_desplazamientos << endl;
}

int main() {
    int lista_datos[] = {64, 25, 12, 22, 11};
    int num_n = sizeof(lista_datos) / sizeof(lista_datos[0]);

    cout << "Arreglo original: ";
    imprimirArreglo(lista_datos, num_n);
    cout << endl;

    ordenacionInsercion(lista_datos, num_n);

    cout << "\nArreglo ordenado: ";
    imprimirArreglo(lista_datos, num_n);

    return 0;
}