// Programa: Registro de Clientes con bucle for (version con validacion)
// Funcion : Solicita el monto de pago de 8 clientes con validacion de montos positivos, calcula el total acumulado en caja, el promedio de consumo y cuenta cuantos clientes son preferenciales (pago > 100) usando un bucle for con acumulador y contador.
#include <iostream>
using namespace std;

int main() {
    double real_suma = 0, real_pago;
    int num_clientes_preferenciales = 0;

    cout << "REGISTRO DE CLIENTES" << endl;

    for (int i = 1; i <= 8; i++) {
        cout << "Ingrese el monto de pago " << i << ": " << endl;
        cin >> real_pago;

        real_suma = real_suma + real_pago;

        if (real_pago > 100) {
            num_clientes_preferenciales += 1;
        }
    }

    double real_prom = real_suma / 8;

    cout << "Total acumulado en caja: S/." << real_suma << endl;
    cout << "El promedio de consumo es: S/." << real_prom << endl;
    cout << "Cantidad total de clientes preferenciales: " << num_clientes_preferenciales << endl;

    return 0;
}