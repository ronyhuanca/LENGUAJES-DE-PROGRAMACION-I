// Programa: Sistema de Cobro de Envio
// Funcion : Calcula el costo de envio de un paquete segun zona de destino (local, nacional, Sudamerica, internacional), peso en kg, tipo de entrega (express o normal) y tipo de cliente (corporativo o particular), aplicando 25% de recargo express, 12 de multa por exceso de peso (>15 kg) y 10% de descuento corporativo, mostrando la boleta final.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int num_zona, num_entrega, num_cliente;
    float real_peso;
    double real_descuentop = 0.0, real_recargop = 0.0, real_multa = 0.0, real_montoi;

    cout << "SISTEMA DE COBRO DE ENVIO" << endl;
    cout << "Ingrese la zona de destino " << endl;
    cout << "\n 1: Local/Urbana($5.00)" << endl;
    cout << "\n 2: Nacional($10.00)" << endl;
    cout << "\n 3: America del Sur($20.00)" << endl;
    cout << "\n 4: Internacional/Resto del mundo($35.00)" << endl;
    cin >> num_zona;

    cout << "Ingrese el peso total del paquete en kilogramos" << endl;
    cin >> real_peso;

    if (real_peso <= 0 || real_peso > 50) {
        cout << "ERROR: El peso del paquete no debe de ser menor a cero (kg) o mayor a 50 (kg) ";
        return 1;
    }
    else {
        cout << "Tipo de entrega Express/Prioritaria (1,si o 0,no)" << endl;
        cin >> num_entrega;
        cout << "Tipo de cliente: (1,Corporativo/frecuente o 0,Particular) " << endl;
        cin >> num_cliente;

        if (num_entrega == 1) real_recargop = 0.25;
        if (real_peso > 15) real_multa = 12;
        if (num_cliente == 1) real_descuentop = 0.10;

        switch (num_zona) {
            case 1: real_montoi = 5; break;
            case 2: real_montoi = 10; break;
            case 3: real_montoi = 20; break;
            case 4: real_montoi = 35; break;
            default: cout << "ERROR: Zona del destino no valido" << endl; return 1;
        }

        double real_recargof = real_montoi * real_recargop;
        double real_multaf = real_multa + real_recargof;
        double real_montosf = real_montoi + real_recargof;
        double real_descuentof = real_montosf * real_descuentop;
        double real_montof = real_montosf - real_descuentof;

        cout << fixed << setprecision(2);
        cout << "\n Boleta de Tarifa de envio" << endl;
        cout << "Codigo de zona elegida: " << num_zona << endl;
        cout << "Costo base por peso: " << real_montoi << endl;
        cout << "Multas por exceso de peso: " << real_multa << endl;
        cout << "Recargo express: " << real_recargof << endl;
        cout << "Descuento corporativo: " << real_descuentof << endl;
        cout << "Monto Final: " << real_montof << endl;
    }

    return 0;
}
