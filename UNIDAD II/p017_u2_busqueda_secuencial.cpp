#include <iostream>
#include <vector>

using namespace std;

int main (){
	int num_n, i, num_valor, num_indice = -1, num_iteracion = 0;
	int lista_arreglo[100];
	
	cout << "Ingrese la cantidad de elementos del arreglo: ";
	cin >> num_n; 
	
	cout << "Ingreso de valores: " << endl; 
	
    for (i = 0; i < num_n; i++) {
        cout << "Elemento [" << i << "]: ";
        cin >> lista_arreglo[i];
        }
	
	cout << "Arreglo : " << endl;
	cout <<  "[ "; 
	
    for (i = 0; i < num_n; i++) {
        cout << lista_arreglo[i] << " ";
    }
    
	cout << "]" << endl;
	
	cout << "Que valor desea buscar? ";
    cin >> num_valor;
    

    for (i = 0; i < num_n; i++) {
        num_iteracion++;                
        if (lista_arreglo[i] == num_valor) {
            num_indice = i;
            break;              
        }
    }
	
    if (num_indice != -1) {
        cout << "Valor buscado: " << num_valor << endl;
        cout << "Indice: " << num_indice << endl;
        cout << "Iteracion: " << num_iteracion << endl;
        cout << "Contenido:  arreglo[" << num_indice << "] = " << lista_arreglo[num_indice] << endl;
    } else {
        cout << "El valor " << num_valor << " NO se encontro en el arreglo"<<endl;
    }

    return 0;
	
}