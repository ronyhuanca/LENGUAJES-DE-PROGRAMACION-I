#include <iostream>

using namespace std;

int main()
{
    int num_filas, num_columnas;
    float real_suma;

    cout << "Ingrese la cantidad de filas: ";
    cin >> num_filas;
    cout << "Ingrese la cantidad de columnas: ";
    cin >> num_columnas;
    
    int lista_matriz[num_filas][num_columnas];

    for (int i = 0; i < num_filas; i++) {
        for (int j = 0; j < num_columnas; j++) {
            cout << "Ingrese el valor para [" << i << "][" << j << "]: ";
            cin >> lista_matriz[i][j];                  
            real_suma+= lista_matriz[i][j];
        }
    }
    
    cout << endl;
    
    cout << "ARREGLO BIDIMENSIONAL"<<endl;
                      
    cout << endl;
    
    for (int i = 0; i < num_filas; i++) {
        for (int j = 0; j < num_columnas; j++) {
            cout << lista_matriz[i][j] << "\t ";
        }
        cout << endl;
    }
    
    cout << "La suma de todos los elementos es: " << real_suma << endl;
}