// [CORREGIDO] variable 'porcentaje' no existe, se usa 'pct' (no compilaba)
#include <iostream>
#include <iomanip>

using namespace std;

int main() {
    float real_sueldo_base, real_bono, real_sueldo_neto, real_pct = 0.0;
    int num_antiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> real_sueldo_base;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> num_antiguedad;

    if (num_antiguedad >= 10) 
        real_pct = 0.15;
    else if (num_antiguedad >= 5)  
        real_pct = 0.10;
    else if (num_antiguedad >= 1) 
        real_pct = 0.05;
    else 
        real_pct = 0.0;

    real_bono = real_sueldo_base * real_pct;
    real_sueldo_neto = real_sueldo_base + real_bono;
    
    cout << fixed << setprecision(2);
    cout << endl;
    cout << "Sueldo base: S/ " << real_sueldo_base << endl;
    cout << "Bono asignado (" << (real_pct * 100) << "%): S/ " << real_bono << endl;
    cout << "Sueldo neto a cobrar: S/ " << real_sueldo_neto << endl;

    return 0;
}