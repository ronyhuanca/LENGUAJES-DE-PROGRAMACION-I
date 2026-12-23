// Programa: Operaciones Basicas
// Funcion : Solicita dos numeros y realiza las cuatro operaciones basicas (suma, resta, multiplicacion y division), validando que no se divida entre cero.
#include <iostream>
using namespace std;

int main() {
    float real_num1, real_num2, real_suma, real_resta, real_multiplicacion, real_division;

    cout << "Sistema de operaciones basicas" << endl;
    cout << "Ingresa el primer numero: ";
    cin >> real_num1;
    cout << "Ingresa el segundo numero: ";
    cin >> real_num2;

    real_suma = real_num1 + real_num2;
    real_resta = real_num1 - real_num2;
    real_multiplicacion = real_num1 * real_num2;

    cout << "\nEl resultado de la suma es: " << real_suma << endl;
    cout << "El resultado de la resta es: " << real_resta << endl;
    cout << "El resultado de la multiplicacion es: " << real_multiplicacion << endl;

    if (real_num2 != 0) {
        real_division = real_num1 / real_num2;
        cout << "El resultado de la division es: " << real_division << endl;
    } else {
        cout << "El resultado de la division es: No se puede dividir entre cero" << endl;
    }

    return 0;
}
