// Programa: Calculo de IMC (version if + switch, 5 categorias)
// Funcion : Solicita peso y estatura, calcula el IMC y lo clasifica en 5 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I y II) usando if/else if para asignar rango y switch para mostrar el resultado.
#include <iostream>
using namespace std;

int main() {
    float real_peso, real_estatura, real_imc;
    int num_opcion_rango;

    cout << "=== CALCULADORA DE INDICE DE MASA CORPORAL ===" << endl;
    cout << "Ingrese su peso en kg: ";
    cin >> real_peso;
    cout << "Ingrese su estatura en metros: ";
    cin >> real_estatura;

    if (real_peso <= 0 || real_estatura <= 0) {
        cout << "ERROR: El peso y la estatura deben ser mayores a 0." << endl;
    } else {
        real_imc = real_peso / (real_estatura * real_estatura);
        cout << "Su IMC es: " << real_imc << endl;

        if (real_imc < 18.5) num_opcion_rango = 1;
        else if (real_imc >= 18.5 && real_imc <= 24.9) num_opcion_rango = 2;
        else if (real_imc >= 25 && real_imc <= 29.9) num_opcion_rango = 3;
        else if (real_imc >= 30.0 && real_imc <= 34.9) num_opcion_rango = 4;
        else num_opcion_rango = 5;

        switch (num_opcion_rango) {
            case 1: cout << "Bajo peso" << endl; break;
            case 2: cout << "Peso Normal" << endl; break;
            case 3: cout << "Sobrepeso" << endl; break;
            case 4: cout << "Obesidad grado I" << endl; break;
            case 5: cout << "Obesidad de grado II" << endl; break;
            default: cout << "No se pudo clasificar el IMC" << endl; break;
        }
    }

    return 0;
}
