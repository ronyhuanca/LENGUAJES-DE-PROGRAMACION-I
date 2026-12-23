// Programa: Conversion Celsius a Fahrenheit
// Funcion : Solicita una temperatura en grados Celsius y la convierte a grados Fahrenheit con la formula F = (C * 1.8) + 32, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    float real_f, real_c;

    cout << "Sistema de conversion de grados Celsius a grados Fahrenheit" << endl;
    cout << "Ingrese grados Celsius: ";
    cin >> real_c;

    real_f = (real_c * 1.8) + 32;

    cout << "La conversion a grados Fahrenheit es: " << real_f;

    return 0;
}
