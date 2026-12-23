#include <iostream>
#include <vector>
#include <algorithm> 

using namespace std;

void selectionSort(vector<int>& lista_arr) {
    int num_n = lista_arr.size();
    
    for (int i = 0; i < num_n - 1; i++) {
        
        int num_min_index = i;
        for (int j = i + 1; j < num_n; j++) {
            if (lista_arr[j] < lista_arr[num_min_index]) {
                num_min_index = j;
            }
        }
        
        
        if (num_min_index != i) {
            swap(lista_arr[i], lista_arr[num_min_index]);
        }
    }
}

int main() {
    int num_cantidad;
    
    cout << "Cuantos numeros deseas ingresar?: ";
    cin >> num_cantidad;
   
    vector<int> lista_numeros(num_cantidad);
    
    cout << "Ingresa los " << num_cantidad << " numeros :" << endl;
    for (int i = 0; i < num_cantidad; i++) {
        cout << "Numero [" << i + 1 << "]: ";
        cin >> lista_numeros[i];
    }
    
    cout << "\nVector original: [ ";
    for (int num_num : lista_numeros) {
        cout << num_num << " ";
    }
    cout << "]" << endl;
    
    selectionSort(lista_numeros);
    
    cout << "Vector ordenado: [ ";
    for (int num_num : lista_numeros) {
        cout << num_num << " ";
    }
    cout << "]" << endl;
    
    return 0;
}