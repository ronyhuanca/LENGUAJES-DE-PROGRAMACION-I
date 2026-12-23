#include <iostream>

using namespace std;

int main() {
    int num_filas, num_columnas;
    
    cout << "Ingrese el numero de filas: ";
    cin >> num_filas;
    cout << "Ingrese el numero de columnas: ";
    cin >> num_columnas;
    
    int lista_matriz[50][50];
    
    cout << "Ingrese los elementos" << endl;
    for (int i = 0; i < num_filas; i++) {
        for (int j = 0; j < num_columnas; j++) {
            cout << "A [" << i << "][" << j << "]: ";
            cin >> lista_matriz[i][j];
        }
    }
    
    for (int i = 0; i < num_filas; i++) {
        for (int j = 0; j <  num_columnas; j++) {
        
            cout << lista_matriz[i][j] << "\t";
        }
        cout << endl; 
    }

    return 0;
}
