// [CORREGIDO] sobraba un '5' despues de la ultima llave (no compilaba)
// Programa: Control de Pasajes - Empresa de Buses Rapido del Sur
// Funcion : Registra el monto pagado por 10 pasajeros usando un bucle for, calcula el dinero total recaudado (acumulador), cuenta cuantos pasajeros pagaron tarifa completa (S/. 15) con un contador, y muestra el total en caja, el promedio pagado y la cantidad de pasajeros con tarifa completa.
#include <iostream>
using namespace std;

int main() {
    double real_suma = 0, real_pago;
    int num_tarifa_completa = 0;

    cout << "EMPRESA DE BUSES RAPIDO DEL SUR" << endl;
    cout << "CONTROL DE PASAJES" << endl;

    for (int i = 1; i <= 10; i++) {
        cout << "Ingrese el monto pagado por el pasajero " << i << ": ";
        cin >> real_pago;

        real_suma = real_suma + real_pago;

        if (real_pago == 15) {
            num_tarifa_completa += 1;
        }
    }

    double real_prom = real_suma / 10;

    cout << "\n--- Resumen del viaje ---" << endl;
    cout << "Dinero total acumulado en caja: S/." << real_suma << endl;
    cout << "Costo promedio pagado por pasajero: S/." << real_prom << endl;
    cout << "Cantidad total de pasajeros con tarifa completa: " << num_tarifa_completa << endl;

    return 0;
}
