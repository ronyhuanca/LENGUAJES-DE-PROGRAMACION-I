// Programa: Mayor de Tres Numeros (version con operadores logicos)
// Funcion : Solicita tres numeros y determina cual es el mayor usando operadores logicos (&&) en una estructura if/else if/else.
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

    if (num_a >= num_b && num_a >= num_c)
        cout << "El numero mayor es: " << num_a << endl;
    else if (num_b >= num_a && num_b >= num_c)
        cout << "El numero mayor es: " << num_b << endl;
    else
        cout << "El numero mayor es: " << num_c << endl;

    return 0;
}
