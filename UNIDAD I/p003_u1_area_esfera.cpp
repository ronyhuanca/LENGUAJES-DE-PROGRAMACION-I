// Programa: Area de una Esfera
// Funcion : Solicita el radio de una esfera y calcula su area superficial con la formula A = 4 * PI * r^2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    const double fijo_pi = 3.14159265358979;
    double real_radio, real_area;

    cout << "Ingrese el radio de la esfera: ";
    cin >> real_radio;

    real_area = 4 * fijo_pi * real_radio * real_radio;

    cout << "El area de la esfera es: " << real_area << endl;

    return 0;
}
