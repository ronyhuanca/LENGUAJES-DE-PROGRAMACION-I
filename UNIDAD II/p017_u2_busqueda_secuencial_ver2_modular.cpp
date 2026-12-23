#include <iostream>
#include <vector>

using namespace std;

void leerArreglo(int lista_arreglo[], int num_n) {
    cout << "Ingreso de valores: " << endl;
    for (int i = 0; i < num_n; i++) {
        cout << "Elemento [" << i+1 << "]: ";
        cin >> lista_arreglo[i];
    }
}
 
void mostrarArreglo(int lista_arreglo[], int num_n) {
    cout << "Arreglo : " << endl;
    cout << "[ ";
    for (int i = 0; i < num_n; i++) {
        cout << lista_arreglo[i] << " ";
    }
    cout << "]" << endl;
}

int busquedaSecuencial(int lista_arreglo[], int num_n, int num_valor, int& dato_iteracion) {
    int num_indice = -1;
    dato_iteracion = 0;
    for (int i = 0; i < num_n; i++) {
        dato_iteracion++;
        if (lista_arreglo[i] == num_valor) {
            num_indice = i;
            break;
        }
    }
    return num_indice;
}

void mostrarResultado(int lista_arreglo[], int num_valor, int num_indice, int num_iteracion) {
    if (num_indice != -1) {
        cout << "Valor buscado: " << num_valor << endl;
        cout << "Indice: " << num_indice << endl;
        cout << "Iteracion: " << num_iteracion << endl;
        cout << "Contenido:  arreglo[" << num_indice << "] = " << lista_arreglo[num_indice] << endl;
    } else {
        cout << "El valor " << num_valor << " NO se encontro en el arreglo" << endl;
    }
}

int main() {
    int num_n, num_valor, num_iteracion;
    int lista_arreglo[100];

    cout << "Ingrese la cantidad de elementos del arreglo: ";
    cin >> num_n;

    leerArreglo(lista_arreglo, num_n);
    mostrarArreglo(lista_arreglo, num_n);

    cout << "Que valor desea buscar? ";
    cin >> num_valor;

    int num_indice = busquedaSecuencial(lista_arreglo, num_n, num_valor, num_iteracion);
    mostrarResultado(lista_arreglo, num_valor, num_indice, num_iteracion);

    return 0;
}