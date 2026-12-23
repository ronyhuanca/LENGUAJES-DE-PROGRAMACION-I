// Programa: Tarificador de Reservas de Hotel
// Funcion : Calcula el costo total de una reserva segun noches de estadia, numero de huespedes, plan de alimentacion y tipo de habitacion, aplicando recargo por huespedes adicionales y 12% de descuento por estadias mayores a 5 noches, mostrando un desglose detallado.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int num_noches = 0, num_hues = 0, num_tipohabitacion = 0, num_plan = 0;
    double real_costo_categoria = 0.0, real_descuento = 0.0, real_multahues = 0.0, real_plancom = 0.0;
    double real_total_pagar = 0.0, real_totalfinal = 0.0;

    cout << "TARIFICADOR DE RESERVAS DE HOTEL" << endl;
    cout << "Ingrese el numero de noches de estadia: ";
    cin >> num_noches;

    if (num_noches <= 0) {
        cout << "ERROR, el numero de noches debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Ingrese el numero de huespedes: ";
    cin >> num_hues;

    if (num_hues < 1) {
        cout << "ERROR, el numero de huespedes debe ser al menos 1" << endl;
        return 1;
    }

    cout << "Plan de alimentacion (1 = Solo desayuno, 2 = Pension Completa): " << endl;
    cin >> num_plan;

    if (num_plan != 1 && num_plan != 2) {
        cout << "ERROR: plan de alimentacion no valido" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de habitacion" << endl;
    cout << "1: Habitacion Estandar (S/.50.00 por noche)" << endl;
    cout << "2: Habitacion Doble (S/.80.00 por noche)" << endl;
    cout << "3: Suite Ejecutiva (S/.140.00 por noche)" << endl;
    cout << "OPCION: ";
    cin >> num_tipohabitacion;

    switch (num_tipohabitacion) {
        case 1: real_costo_categoria = 50.00; break;
        case 2: real_costo_categoria = 80.00; break;
        case 3: real_costo_categoria = 140.00; break;
        default: cout << "ERROR: tipo de habitacion no valida" << endl; return 1;
    }

    if (num_tipohabitacion == 1 && num_hues > 1) real_multahues = (num_hues - 1) * 15;
    if (num_tipohabitacion == 2 && num_hues > 2) real_multahues = (num_hues - 2) * 15;
    if (num_tipohabitacion == 3 && num_hues > 3) real_multahues = (num_hues - 3) * 15;

    if (num_plan == 2) real_plancom = 25 * num_hues;

    real_total_pagar = ((real_costo_categoria + real_plancom) + real_multahues) * num_noches;

    if (num_noches > 5) real_descuento = real_total_pagar * 0.12;

    real_totalfinal = real_total_pagar - real_descuento;

    cout << fixed << setprecision(2);
    cout << "--------------- Desglose ---------------" << endl;

    if (num_tipohabitacion == 1) cout << "Tipo de habitacion : Habitacion Estandar " << endl;
    if (num_tipohabitacion == 2) cout << "Tipo de habitacion : Habitacion Doble " << endl;
    if (num_tipohabitacion == 3) cout << "Tipo de habitacion : Suite Ejecutiva " << endl;

    cout << "Subtotal de alojamiento: S/." << real_costo_categoria * num_noches << endl;

    if (num_tipohabitacion == 1 && num_hues > 1) cout << "Recargo por huespedes adicionales: S/." << real_multahues * num_noches << endl;
    if (num_tipohabitacion == 2 && num_hues > 2) cout << "Recargo por huespedes adicionales: S/." << real_multahues * num_noches << endl;
    if (num_tipohabitacion == 3 && num_hues > 3) cout << "Recargo por huespedes adicionales: S/." << real_multahues * num_noches << endl;

    cout << "Costo de alimentacion: S/." << real_plancom * num_noches << endl;

    if (num_noches > 5) {
        cout << "Descuento por estadia larga: S/." << real_descuento << endl;
        cout << "Monto total a pagar: S/." << real_totalfinal << endl;
    } else {
        cout << "Monto total a pagar: S/." << real_total_pagar << endl;
    }

    return 0;
}
