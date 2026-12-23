// Programa: Area y Perimetro de un Rectangulo
// Funcion : Solicita la base y la altura de un rectangulo y calcula su area (base * altura) y su perimetro (2 * (base + altura)), mostrando ambos resultados.
#include <iostream>
using namespace std;

int main() {
    double real_base, real_altura, real_area, real_perimetro;

    cout << "Ingrese la base del rectangulo: ";
    cin >> real_base;
    cout << "Ingrese la altura del rectangulo: ";
    cin >> real_altura;

    real_area = real_base * real_altura;
    real_perimetro = 2 * (real_base + real_altura);

    cout << "El area del rectangulo es: " << real_area << endl;
    cout << "El perimetro del rectangulo es: " << real_perimetro << endl;

    return 0;
}
