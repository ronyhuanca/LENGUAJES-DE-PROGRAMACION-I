#include <iostream>
#include <iomanip>
using namespace std;

float obtenerPorcentaje(int num_antiguedad) {
    if (num_antiguedad >= 10) return 0.15;
    if (num_antiguedad >= 5)  return 0.10;
    if (num_antiguedad >= 1)  return 0.05;
    return 0.0;
}

int main() {
    float real_sueldo_base, real_pct, real_bono;
    int num_antiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> real_sueldo_base;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> num_antiguedad;

    real_pct = obtenerPorcentaje(num_antiguedad);
    real_bono = real_sueldo_base * real_pct;

    cout << fixed << setprecision(2) << endl;
    cout << "Sueldo base: S/ " << real_sueldo_base << endl;
    cout << "Bono asignado (" << (real_pct * 100) << "%): S/ " << real_bono << endl;
    cout << "Sueldo neto a cobrar: S/ " << real_sueldo_base + real_bono << endl;

    return 0;
}