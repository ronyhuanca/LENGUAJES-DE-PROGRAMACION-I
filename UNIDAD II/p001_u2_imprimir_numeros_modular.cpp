#include <iostream>

void imprimirNumeros(int num_inicio, int num_fin); // Declaración de prototipo

int main() {
    imprimirNumeros(1, 10);
    return 0; //falta
}

// ImprimirNumeros (int inicio, int fin)
void imprimirNumeros(int num_inicio, int num_fin) { //funcion
    for (int i = num_inicio; i <= num_fin; ++i) {
        std::cout << i << " ";
    }
    std::cout << std::endl;
}