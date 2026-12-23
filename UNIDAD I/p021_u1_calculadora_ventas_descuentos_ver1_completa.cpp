// Programa: Sistema de Ventas y Descuentos
// Funcion : Solicita el monto de compra y el tipo de cliente (Regular 5%, Miembro 10%, VIP 20%), aplica un 5% adicional si el monto supera 200, y muestra el desglose del descuento y el monto final a pagar.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double real_monto_original;
    int num_tipodecliente;
    double real_descuento_porcentaje = 0.0;
    double real_descuento_adicional = 0.0;
    double real_porcentaje_total = 0.0;
    double real_monto_descuento = 0.0;
    double real_monto_final = 0.0;

    cout << "Sistema de ventas y descuentos" << endl;
    cout << "Ingrese el monto total de la compra S/. ";
    cin >> real_monto_original;

    if (real_monto_original <= 0) {
        cout << "ERROR, el monto debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de cliente" << endl;
    cout << "1: Cliente regular" << endl;
    cout << "2: Cliente miembro" << endl;
    cout << "3: Cliente VIP" << endl;
    cout << "OPCION: ";
    cin >> num_tipodecliente;

    switch (num_tipodecliente) {
        case 1: real_descuento_porcentaje = 0.05; break;
        case 2: real_descuento_porcentaje = 0.10; break;
        case 3: real_descuento_porcentaje = 0.20; break;
        default: cout << "ERROR: Opcion del cliente no valida" << endl; return 1;
    }

    if (real_monto_original > 200.00) real_descuento_adicional = 0.05;

    real_porcentaje_total = real_descuento_porcentaje + real_descuento_adicional;
    real_monto_descuento = real_monto_original * real_porcentaje_total;
    real_monto_final = real_monto_original - real_monto_descuento;

    cout << fixed << setprecision(2);
    cout << "Monto original: S/. " << real_monto_original << endl;
    cout << "Descuento total aplicado: " << (real_porcentaje_total * 100) << "%" << endl;
    cout << "Monto de descuento: S/. " << real_monto_descuento << endl;
    cout << "Monto final a pagar: S/. " << real_monto_final << endl;

    return 0;
}
