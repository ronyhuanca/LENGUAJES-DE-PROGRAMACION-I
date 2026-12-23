
#include <iostream>
using namespace std;

void Hanoi(int num_n, char letra_a, char letra_b, char letra_c) {
    if (num_n == 1) {
        cout << "Mover disco 1 de " << letra_a
             << " hacia " << letra_c << endl;
    }
    else {
        Hanoi(num_n - 1, letra_a, letra_c, letra_b);

        cout << "Mover disco " << num_n << " de "
             << letra_a << " hacia " << letra_c << endl;

        Hanoi(num_n - 1, letra_b, letra_a, letra_c);
    }
}

int main() {
    int num_n;

    cout << "TORRES DE HANOI" << endl;
    cout << "Ingrese el numero de discos: ";
    cin >> num_n;

    Hanoi(num_n, 'A', 'B', 'C');

    cout << "Total de movimientos: "
         << (1 << num_n) - 1 << endl;

    return 0;
}
