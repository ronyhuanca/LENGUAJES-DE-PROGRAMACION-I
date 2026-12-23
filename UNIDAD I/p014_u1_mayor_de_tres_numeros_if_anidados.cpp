// Programa: Mayor de Tres Numeros (version con if anidados y >=)
// Funcion : Solicita tres numeros y determina cual es el mayor usando if anidados con comparaciones >=, manejando correctamente los empates.
#include <iostream>
using namespace std;

int main() {
    int num_a, num_b, num_c;

    cout << "Ingrese el valor de A" << endl;
    cin >> num_a;
    cout << "Ingrese el valor de B" << endl;
    cin >> num_b;
    cout << "Ingrese el valor de C" << endl;
    cin >> num_c;

    if (num_a >= num_b) {
        if (num_a >= num_c) {
            cout << "El numero mayor es: " << num_a << endl;
        } else {
            cout << "El numero mayor es: " << num_c << endl;
        }
    }
    else if (num_b >= num_c) {
        cout << "El numero mayor es: " << num_b << endl;
    }
    else {
        cout << "El numero mayor es: " << num_c << endl;
    }

    return 0;
}
