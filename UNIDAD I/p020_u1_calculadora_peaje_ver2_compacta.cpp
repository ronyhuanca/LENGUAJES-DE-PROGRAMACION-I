// Programa: Sistema de Cobro de Peaje (version compacta)
// Funcion : Calcula el cobro de peaje segun categoria del vehiculo (auto, autobus, camion), peso en toneladas y pase electronico de telepeaje, aplicando 15% de descuento con pase y multa por exceso de peso (camion >= 12 toneladas).
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int num_vehiculo, num_pase;
    float real_peso;
    double real_descuentop = 0.0;
    double real_multa = 0.0;
    double real_montoi;

    cout << "SISTEMA DE COBRO DE PEAJE" << endl;
    cout << "Ingrese la categoria del vehiculo " << endl;
    cout << "\n 1: Auto/Camioneta($3.00)" << endl;
    cout << "\n 2: Autobus($6.00)" << endl;
    cout << "\n 3: Camion de carga($10.00)" << endl;
    cin >> num_vehiculo;

    cout << "Ingrese el peso total del vehiculo en toneladas" << endl;
    cin >> real_peso;

    if (real_peso <= 0) {
        cout << "ERROR: El peso del vehiculo ingresado debe de ser mayor a cero ";
        return 1;
    }
    else {
        cout << "Cuenta con pase electronico (Telepeaje)? (1,si o 0,no)" << endl;
        cin >> num_pase;

        if (num_pase == 1) real_descuentop = 0.15;
        if (num_vehiculo == 3 && real_peso >= 12) real_multa = (real_peso - 12) * 2.5;

        switch (num_vehiculo) {
            case 1: real_montoi = 3; break;
            case 2: real_montoi = 6; break;
            case 3: real_montoi = 10; break;
            default: cout << "ERROR: Codigo del servicio no valido" << endl; return 1;
        }

        double real_descuentof = real_montoi * real_descuentop;
        double real_montof = real_montoi - real_descuentof + real_multa;

        cout << fixed << setprecision(2);
        cout << "\n Boleta de Peaje" << endl;
        cout << "Monto Original: " << real_montoi << endl;
        cout << "Descuento total: " << real_descuentof << endl;
        cout << "Multas por exceso de peso: " << real_multa << endl;
        cout << "Monto Final: " << real_montof << endl;
    }

    return 0;
}
