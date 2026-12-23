// Programa: Calculo de IMC (version con if + switch, pow, rango corregido)
// Funcion : Solicita el peso y la estatura, calcula el IMC usando pow, lo clasifica en 5 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I y II) mediante if/else if para asignar rango y switch para mostrar el diagnostico.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float real_peso, real_estatura, fijo_imc;
    int num_opcion_rango;

    cout << "Calculo del Indice de masa corporal" << endl;
    cout << "Ingrese su peso (kg): ";
    cin >> real_peso;
    cout << "Ingrese su talla (m): ";
    cin >> real_estatura;

    if (real_peso <= 0 || real_estatura <= 0) {
        cout << "\nError: el peso y estatura deben ser mayores a cero\n" << endl;
    }
    else {
        fijo_imc = real_peso / pow(real_estatura, 2);

        if (fijo_imc < 18.5) num_opcion_rango = 1;
        else if (fijo_imc >= 18.5 && fijo_imc <= 24.9) num_opcion_rango = 2;
        else if (fijo_imc >= 25.00 && fijo_imc <= 29.9) num_opcion_rango = 3;
        else if (fijo_imc >= 30.00 && fijo_imc <= 34.9) num_opcion_rango = 4;
        else num_opcion_rango = 5;

        cout << "Su Indice de masa corporal calculado es: " << fijo_imc << " kg/m2" << endl;
        cout << "\nDiagnostico: ";

        switch (num_opcion_rango) {
            case 1: cout << "Bajo peso" << endl; break;
            case 2: cout << "Peso normal" << endl; break;
            case 3: cout << "Sobrepeso" << endl; break;
            case 4: cout << "Obesidad grado 1" << endl; break;
            case 5: cout << "Obesidad grado 2" << endl; break;
            default: cout << "No se pudo clasificar el IMC" << endl; break;
        }
    }

    return 0;
}
