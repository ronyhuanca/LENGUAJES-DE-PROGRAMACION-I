// Programa: Area del Circulo
// Funcion : Solicita el radio de un circulo y calcula su area con la formula PI * radio^2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    const double fijo_pi = 3.14159265358979;
    double real_radio, real_area;

    cout << "Ingrese el radio del circulo: ";
    cin >> real_radio;

    real_area = fijo_pi * real_radio * real_radio;

    cout << "El area del circulo es: " << real_area << endl;

    return 0;
}
