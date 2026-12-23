#include <iostream>
#include <iomanip>

using namespace std;

void retiro(float & dato_saldo) {
    float real_monto;
	cout << "CAJERO UTOMATICO" << endl;
    cout << "Ingrese el monto a retirar: S/ ";
    cin >> real_monto;
    
    if (real_monto <= 0) {
        cout << "Error: El monto debe ser mayor a 0.\n";
    } else if (real_monto > dato_saldo) {
        cout << "Error: Fondos insuficientes. Saldo disponible: S/ " << dato_saldo << "\n";
    } else {
        dato_saldo -= real_monto;
        cout << "Retiro exitoso. Nuevo saldo: S/ " << dato_saldo << "\n";
    }
}
int main() {
	float real_saldo = 2000.00f;
	int num_opcion;
    cout << fixed << setprecision(2);
	cout << "CAJERO AUTOMATICO" << endl;
    while (true) {
        cout << "\n[1] Consultar saldo\n[2] Retirar dinero\n[3] Salir\nElija una opcion: ";
        cin >> num_opcion;
        if (num_opcion == 1)
            cout << "Su saldo actual es: S/ " << real_saldo << "\n";
        else if (num_opcion == 2) 
            retiro(real_saldo);
        else if (num_opcion == 3) 
            cout << "Hasta luego!\n";
            break;
    }
    return 0;
}