// Programa: Area de una Elipse
// Funcion : Solicita el semieje mayor y el semieje menor de una elipse y calcula su area con la formula A = PI * a * b, mostrando el resultado.
#include <iostream>
using namespace std;

int main() {
    const double fijo_pi = 3.14159265358979;
    double real_semieje_mayor, real_semieje_menor, real_area;

    cout << "Ingrese el semieje mayor: ";
    cin >> real_semieje_mayor;
    cout << "Ingrese el semieje menor: ";
    cin >> real_semieje_menor;

    real_area = fijo_pi * real_semieje_mayor * real_semieje_menor;

    cout << "El area de la elipse es: " << real_area << endl;

    return 0;
}
