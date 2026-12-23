// Programa: Ecuacion de Segundo Grado (version completa)
// Funcion : Resuelve una ecuacion cuadratica ax^2 + bx + c = 0, cubriendo todos los casos: a=0 (lineal, infinitas o sin solucion), discriminante > 0 (raices reales distintas), = 0 (raiz doble) y < 0 (raices complejas conjugadas con complex<double>).
#include <iostream>
#include <complex>
#include <cmath>
using namespace std;

int main() {
    double real_a, real_b, real_c;

    cout << "=== Resolucion de ecuaciones de segundo grado (ax^2 + bx + c = 0) ===\n";
    cout << "Ingrese el coeficiente a: ";
    cin >> real_a;
    cout << "Ingrese el coeficiente b: ";
    cin >> real_b;
    cout << "Ingrese el coeficiente c: ";
    cin >> real_c;

    if (real_a == 0) {
        if (real_b == 0) {
            if (real_c == 0)
                cout << "\nCualquier valor de x es solucion (0 = 0).\n";
            else
                cout << "\nNo tiene solucion (ecuacion inconsistente).\n";
        } else {
            double real_x = -real_c / real_b;
            cout << "\nEs una ecuacion lineal. Solucion: x = " << real_x << "\n";
        }
        return 0;
    }

    double real_discriminante = real_b * real_b - 4 * real_a * real_c;

    cout << "\nDiscriminante: " << real_discriminante << "\n";

    if (real_discriminante > 0) {
        double real_x1 = (-real_b + sqrt(real_discriminante)) / (2 * real_a);
        double real_x2 = (-real_b - sqrt(real_discriminante)) / (2 * real_a);
        cout << "Raices reales y distintas:\n";
        cout << "x1 = " << real_x1 << "\n";
        cout << "x2 = " << real_x2 << "\n";
    } else if (real_discriminante == 0) {
        double real_x = -real_b / (2 * real_a);
        cout << "Raiz real doble:\n";
        cout << "x = " << real_x << "\n";
    } else {
        complex<double> dato_x1((-real_b) / (2 * real_a),  sqrt(-real_discriminante) / (2 * real_a));
        complex<double> dato_x2((-real_b) / (2 * real_a), -sqrt(-real_discriminante) / (2 * real_a));
        cout << "Raices complejas conjugadas:\n";
        cout << "x1 = " << dato_x1.real() << " + " << dato_x1.imag() << "i\n";
        cout << "x2 = " << dato_x2.real() << " - " << abs(dato_x2.imag()) << "i\n";
    }

    return 0;
}
