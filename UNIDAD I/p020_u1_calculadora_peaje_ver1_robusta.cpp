// Programa: Calculadora de Peaje y Exceso de Carga
// Funcion : Solicita el peso del vehiculo, pase de telepeaje y categoria (auto, autobus, camion), calcula el costo base, aplica 15% de descuento con pase electronico y multa por exceso de peso (camion >= 12 toneladas), mostrando el desglose final.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double real_peso_v;
    int num_categoria;
    double real_costo_categoria = 0.0;
    double real_descuento_telepeaje = 0.0;
    double real_multa_peso = 0.0;
    int num_pase_telepeaje = 0;
    double real_total_pagar = 0.0;

    cout << "CALCULADORA DE PEAJE Y EXCESO DE CARGA" << endl;
    cout << "Ingrese el peso total del vehiculo en toneladas: ";
    cin >> real_peso_v;

    if (real_peso_v <= 0) {
        cout << "ERROR, el peso del vehiculo debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Cuenta con pase electronico de telepeaje (1 = Si, 0 = No): " << endl;
    cin >> num_pase_telepeaje;

    cout << "Seleccione la categoria del vehiculo" << endl;
    cout << "1: Auto / camioneta ($3.00)" << endl;
    cout << "2: Autobus ($6.00)" << endl;
    cout << "3: Camion de carga ($10.00)" << endl;
    cout << "OPCION: ";
    cin >> num_categoria;

    switch (num_categoria) {
        case 1: real_costo_categoria = 3.00; break;
        case 2: real_costo_categoria = 6.00; break;
        case 3: real_costo_categoria = 10.00; break;
        default: cout << "ERROR: Opcion de categoria no valida" << endl; return 1;
    }

    if (num_categoria == 3 && real_peso_v >= 12) {
        real_multa_peso = (real_peso_v - 12) * 2.5;
    }

    if (num_pase_telepeaje == 1) {
        real_descuento_telepeaje = real_costo_categoria * 0.15;
    }

    real_total_pagar = (real_costo_categoria - real_descuento_telepeaje) + real_multa_peso;

    cout << fixed << setprecision(2);
    cout << "--------------- Desglose ---------------" << endl;
    cout << "Costo base de la categoria: $" << real_costo_categoria << endl;
    cout << "Descuento aplicado por pase de Telepeaje: $" << real_descuento_telepeaje << endl;
    cout << "Penalizacion por exceso de peso: $" << real_multa_peso << endl;
    cout << "Monto final a pagar: $" << real_total_pagar << endl;

    return 0;
}
