// Programa: Ecuacion de Segundo Grado (version basica)
// Funcion : Solicita los coeficientes a, b y c de una ecuacion cuadratica, calcula el discriminante y muestra las raices reales (d > 0), raiz doble (d = 0) o complejas (d < 0).
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float real_a, real_b, real_c, real_d, real_x1, real_x2, real_pt_r, real_pt_i;

    cout << "Ingrese el valor de a: ";
    cin >> real_a;
    cout << "Ingrese el valor de b: ";
    cin >> real_b;
    cout << "Ingrese el valor de c: ";
    cin >> real_c;

    real_d = (real_b * real_b) - (4 * real_a * real_c);

    if (real_d > 0) {
        real_x1 = (-real_b + sqrt(real_d)) / (2 * real_a);
        real_x2 = (-real_b - sqrt(real_d)) / (2 * real_a);
        cout << "\nLas raices son reales y diferentes:" << endl;
        cout << "x1 = " << real_x1 << endl;
        cout << "x2 = " << real_x2 << endl;
    } else if (real_d == 0) {
        real_x1 = -real_b / (2 * real_a);
        cout << "\nLa raiz es real y doble (x1 = x2):" << endl;
        cout << "x1 = x2 = " << real_x1 << endl;
    } else {
        real_pt_r = -real_b / (2 * real_a);
        real_pt_i = sqrt(-real_d) / (2 * real_a);
        cout << "\nLas raices son complejas:" << endl;
        cout << "x1 = " << real_pt_r << " + " << real_pt_i << "i" << endl;
        cout << "x2 = " << real_pt_r << " - " << real_pt_i << "i" << endl;
    }

    return 0;
}
