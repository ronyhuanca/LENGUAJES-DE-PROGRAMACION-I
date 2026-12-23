#include <iostream>

using namespace std;

void hanoi(int num_n, char letra_origen, char letra_auxiliar, char letra_destino) {
    if (num_n == 1) {
        cout << "Mover disco 1 de " << letra_origen << " a " << letra_destino << endl;
        return;
    }
    hanoi(num_n - 1, letra_origen, letra_destino, letra_auxiliar);
    cout << "Mover disco " << num_n << " de " << letra_origen << " a " << letra_destino << endl;
    hanoi(num_n - 1, letra_auxiliar, letra_origen, letra_destino);
}

int main() {
    int num_n;
    cout << "Ingrese el numero de discos: ";
    cin >> num_n;
    hanoi(num_n, 'A', 'B', 'C');
    return 0;
}