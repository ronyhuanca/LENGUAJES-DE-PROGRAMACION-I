// Programa: Area de un Triangulo
// Funcion : Solicita la base y la altura de un triangulo y calcula su area con la formula (base * altura) / 2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    float real_base, real_altura, real_area;

    cout << "Sistema de calculo de area de un triangulo" << endl;
    cout << "Ingrese la base: ";
    cin >> real_base;
    cout << "Ingrese la altura: ";
    cin >> real_altura;

    real_area = (real_base * real_altura) / 2;

    cout << "El area del triangulo es: " << real_area << endl;

    return 0;
}
