// [CORREGIDO] archivo mezclado con varias versiones; se rescato el programa completo (suma por filas y columnas)
#include <iostream>

using namespace std;

int main() {
    int num_filas, num_columnas;

    cout << "Ingrese el numero de filas: ";
    cin >> num_filas;
    cout << "Ingrese el numero de columnas: ";
    cin >> num_columnas;

    int lista_matriz[50][50];
    int lista_suma_col[50] = {0};

    cout << "Ingreso de elementos";
    for (int i = 0; i < num_filas; i++) {
        for (int j = 0; j < num_columnas; j++) {
            cout << "Elemento [" << i << "][" << j << "]: ";
            cin >> lista_matriz[i][j];
            lista_suma_col[j] += lista_matriz[i][j];
        }
    }

    cout << "Matriz y suma por filas" << endl ;
    for (int i = 0; i < num_filas; i++) {
        int num_suma_fila = 0;
        for (int j = 0; j < num_columnas; j++) {
            cout << lista_matriz[i][j] << "\t";
            num_suma_fila += lista_matriz[i][j];
        }
        cout << "| Suma fila: " << num_suma_fila << endl;
    }

    cout << "Suma de cada columna:\n";	
    for (int j = 0; j < num_columnas; j++) {
        cout << lista_suma_col[j] << "\t";
    }
    cout << endl;

    return 0;
}
