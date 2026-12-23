#include <iostream>

using namespace std;

int main() {
    int lista_arreglo[5] = {64, 25, 12, 22, 11};
    int num_buscar;
    cout << "BUSQUEDA SECUENCIAL" << endl;
    cout << "Ingrese el numero que desea buscar: ";
    cin >> num_buscar;
    cout << "Arreglo: [64, 25, 12, 22, 11]" << endl;
    cout << "Buscar: " << num_buscar << endl << endl;
    
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int num_encontrado = 0; 
    for (int i = 0; i < 5; i++) {
        int num_iteracion = i + 1;
        
        if (lista_arreglo[i] == num_buscar) {
            cout << num_iteracion << "\t\t " << i << "\t " << lista_arreglo[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << num_iteracion << endl;
            cout << "contenido: " << lista_arreglo[i] << endl;
            num_encontrado = 1; 
            break;
        } else {
            cout << num_iteracion << "\t\t " << i << "\t " << lista_arreglo[i] << "\t\t No" << endl;
        }
    }
    if (num_encontrado == 0) {
        cout << endl << "El numero " << num_buscar << " no se encuentra en el arreglo." << endl;
    }
    
    return 0;
}