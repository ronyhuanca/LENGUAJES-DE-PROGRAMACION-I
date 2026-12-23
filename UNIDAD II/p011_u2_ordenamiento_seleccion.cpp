#include <iostream>
#include <vector>
#include <algorithm> // Necesario para usar swap()

using namespace std;

// Función para ordenar un vector usando Selection Sort
void selectionSort(vector<int>& lista_arr) {
    int num_n = lista_arr.size();
    
    for (int i = 0; i < num_n - 1; i++) {
        // Encontrar el índice del elemento mínimo en la porción no ordenada
        int num_min_index = i;
        for (int j = i + 1; j < num_n; j++) {
            if (lista_arr[j] < lista_arr[num_min_index]) {
                num_min_index = j;
            }
        }
        
        // Intercambiar el elemento mínimo encontrado con el primer elemento de la sección no ordenada
        if (num_min_index != i) {
            swap(lista_arr[i], lista_arr[num_min_index]);
        }
    }
}

// --- Código para probarlo ---
int main() {
    // Datos del ejemplo
    vector<int> lista_numeros = {8, 3, 6, 2, 5};
    
    cout << "Vector original: ";
    for(int num_num : lista_numeros) cout << num_num << " ";
    cout << endl;
    
    // Llamamos a la función
    selectionSort(lista_numeros);
    
    cout << "Vector ordenado: ";
    for(int num_num : lista_numeros) cout << num_num << " ";
    cout << endl;
    
    return 0;
}