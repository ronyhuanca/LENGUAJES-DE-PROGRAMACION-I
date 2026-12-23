#include <iostream>

using namespace std;
int main() {
    int num_n, num_buscar;
    int lista_arreglo[100]; 
    cout << "Ingrese la cantidad de numeros a ingresar: ";
    cin >> num_n;
    cout << "Ingrese los " << num_n << " numeros:" << endl;
    for (int i = 0; i < num_n; i++) {
        cout << "Numero [" << i<< "]: ";
        cin >> lista_arreglo[i];
    }
    cout << "\nIngrese el numero que va a buscar: ";
    cin >> num_buscar;
    cout << "Arreglo ingresado: [";
    for (int i = 0; i < num_n; i++) {
        cout << lista_arreglo[i];
        if (i < num_n - 1)
            cout << ", ";
    }
    cout << "]" << endl;
    cout << "Buscar: " << num_buscar << endl << endl;
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int num_encontrado = 0;
    for (int i = 0; i < num_n; i++) {
        int num_iteracion = i + 1;
        if (lista_arreglo[i] == num_buscar) {
            cout << num_iteracion << "\t\t " << i << "\t " << lista_arreglo[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << num_iteracion << endl;
            cout << "contenido: " << lista_arreglo[i] << endl;
            num_encontrado = 1;
            break;
        } else 
            cout << num_iteracion << "\t\t " << i << "\t " << lista_arreglo[i] << "\t\t No" << endl;
    }
    if (num_encontrado == 0)
        cout << endl << "El numero " << num_buscar << " no se encuentra en el arreglo." << endl;
    return 0;
}