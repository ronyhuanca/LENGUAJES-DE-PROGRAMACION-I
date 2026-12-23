// Programa: Teorema de Pitagoras
// Funcion : Solicita los dos catetos de un triangulo rectangulo y calcula la hipotenusa con la formula hip = sqrt(ca^2 + co^2), mostrando el resultado por pantalla.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    double real_ca, real_co, real_hip;

    cout << "Ingrese el cateto ca: ";
    cin >> real_ca;
    cout << "Ingrese el cateto co: ";
    cin >> real_co;

    real_hip = sqrt(real_ca * real_ca + real_co * real_co);

    cout << "La hipotenusa es: " << real_hip << endl;

    return 0;
}
