// Programa: Hipotenusa de un Triangulo (version con math.h y pow)
// Funcion : Solicita los dos catetos de un triangulo rectangulo y calcula la hipotenusa usando la libreria math.h y la funcion pow para elevar al cuadrado, aplicando el Teorema de Pitagoras.
#include <iostream>
#include <math.h>
using namespace std;

int main() {
    float real_a, real_b, real_h;

    cout << "Sistema de calculo de hipotenusa de un triangulo rectangulo!" << endl;
    cout << "Ingrese el valor del cateto a: ";
    cin >> real_a;
    cout << "Ingrese el valor del cateto b: ";
    cin >> real_b;

    real_h = sqrt(pow(real_a, 2) + pow(real_b, 2));

    cout << "La Hipotenusa es: " << real_h << endl;

    return 0;
}
