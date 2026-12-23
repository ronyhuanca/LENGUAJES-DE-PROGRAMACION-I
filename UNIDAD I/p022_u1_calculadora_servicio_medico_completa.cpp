// Programa: Calculadora de Triaje y Costos de Consulta Medica (version completa)
// Funcion : Calcula el costo de una consulta segun el servicio (Medicina General, Pediatria, Cardiologia, Traumatologia), aplica 25% de descuento a mayores de 65 anios y 20% de recargo en horario nocturno, advirtiendo si un adulto intenta atenderse en Pediatria.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int num_edad, num_tipo_servicio, num_horario_nocturno = 0;
    double real_costo_servicio = 0.0;
    double real_descuento_adulto_mayor = 0.0;
    double real_recargo_nocturno = 0.0;
    double real_total_pagar = 0.0;

    cout << "CALCULADORA DE TRIAJE Y COSTOS DE CONSULTA MEDICA" << endl;
    cout << "Ingrese su edad: ";
    cin >> num_edad;

    cout << "Es horario de emergencia nocturna? (1 = Si, 0 = No): " << endl;
    cin >> num_horario_nocturno;

    if (num_edad <= 0) {
        cout << "ERROR, la edad debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de servicio" << endl;
    cout << "1: Medicina General ($30.00)" << endl;
    cout << "2: Pediatria ($45.00)" << endl;
    cout << "3: Cardiologia ($70.00)" << endl;
    cout << "4: Traumatologia ($60.00)" << endl;
    cout << "OPCION: ";
    cin >> num_tipo_servicio;

    switch (num_tipo_servicio) {
        case 1: real_costo_servicio = 30.00; break;
        case 2: real_costo_servicio = 45.00; break;
        case 3: real_costo_servicio = 70.00; break;
        case 4: real_costo_servicio = 60.00; break;
        default: cout << "ERROR: Opcion del servicio no valida" << endl; return 1;
    }

    if (num_tipo_servicio == 2 && num_edad >= 18) {
        cout << "El paciente tiene 18 anos o mas, debe ser atendido en Medicina General." << endl;
    }

    if (num_edad >= 65) real_descuento_adulto_mayor = real_costo_servicio * 0.25;
    if (num_horario_nocturno == 1) real_recargo_nocturno = real_costo_servicio * 0.20;

    real_total_pagar = (real_costo_servicio - real_descuento_adulto_mayor) + real_recargo_nocturno;

    cout << fixed << setprecision(2);
    cout << "Costo del servicio: $" << real_costo_servicio << endl;
    cout << "Descuento aplicado: $" << real_descuento_adulto_mayor << endl;
    cout << "Recargo nocturno: $" << real_recargo_nocturno << endl;
    cout << "Monto final a pagar: $" << real_total_pagar << endl;

    return 0;
}
