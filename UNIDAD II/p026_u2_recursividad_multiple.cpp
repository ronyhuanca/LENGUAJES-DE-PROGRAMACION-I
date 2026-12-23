#include <iostream>

using namespace std;

long long esc(int num_n) {
    if (num_n == 1) {
        return 1;
    }
    if (num_n == 2) {
        return 2;
    }
    return esc(num_n - 1) + esc(num_n - 2);
}

int main() {
    int num_n;
    cout << "Ingresa el valor de n: ";
    cin >> num_n;

    if (num_n <= 0) {
        cout << "Por favor, ingresa un numero entero positivo." << endl;
        return 1;
    }

    cout << "Resultado: " << esc(num_n) << endl;
    return 0;
}