// Programa: Mayor de Tres Numeros (version con if anidados y >)
// Funcion : Solicita tres numeros y determina cual es el mayor usando if anidados con comparaciones estrictas (>), mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    int num_a, num_b, num_c;

    cout << "Ingrese el valor de A: ";
    cin >> num_a;
    cout << "Ingrese el valor de B: ";
    cin >> num_b;
    cout << "Ingrese el valor de C: ";
    cin >> num_c;

    if (num_a >= num_b) {
        if (num_a >= num_c) {
            cout << "El numero mayor es: " << num_a << endl;
        } else {
            cout << "El numero mayor es: " << num_c << endl;
        }
    }
    else {
        if (num_c >= num_b) {
            cout << "El numero mayor es: " << num_c << endl;
        } else {
            cout << "El numero mayor es: " << num_b << endl;
        }
    }

    return 0;
}
