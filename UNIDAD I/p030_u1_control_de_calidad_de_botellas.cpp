// Programa: Control de Calidad de Botellas
// Funcion : Solicita el peso de 8 botellas, valida que sean mayores a 0 (saltando los invalidos con continue), calcula la suma, el promedio (dividiendo entre los validos), el peso maximo, el peso minimo y cuenta cuantas botellas tienen bajo peso (< 490 gramos) usando un bucle for con acumulador, contador y max/min.
#include <iostream>
using namespace std;

int main() {
    double fijo_max = 0, fijo_min = 999, real_suma = 0, real_prom = 0, real_p = 0;
    int fijo_bajop = 0, num_validos = 0;

    cout << "CONTROL DE CALIDAD EN PLANTA INDUSTRIAL" << endl;

    for (int i = 1; i <= 8; i++) {
        cout << "Ingrese el peso de la botella " << i << ": ";
        cin >> real_p;

        if (real_p <= 0) {
            cout << "El peso ingresado debe ser mayor a 0" << endl;
            continue;
        }

        real_suma = real_suma + real_p;
        num_validos++;

        if (real_p > fijo_max) fijo_max = real_p;
        if (real_p < fijo_min) fijo_min = real_p;
        if (real_p < 490) fijo_bajop += 1;
    }

    if (num_validos > 0) {
        real_prom = real_suma / num_validos;
    } else {
        real_prom = 0;
    }

    cout << "Suma total de pesos: " << real_suma << endl;
    cout << "Promedio de pesos: " << real_prom << endl;
    cout << "Peso minimo: " << fijo_min << endl;
    cout << "Peso maximo: " << fijo_max << endl;
    cout << "Total de botellas con bajo peso: " << fijo_bajop << endl;

    return 0;
}