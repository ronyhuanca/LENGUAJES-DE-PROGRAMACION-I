// Programa: Calculo de IMC (version con if/else anidados y pow)
// Funcion : Solicita el peso y la estatura, calcula el IMC usando pow, y lo clasifica en 6 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I, II y III) mediante if/else anidados en cascada.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float real_peso, real_estatura, fijo_imc;

    cout << "Ingrese su peso (kg): ";
    cin >> real_peso;
    cout << "Ingrese su estatura (m): ";
    cin >> real_estatura;

    if (real_peso <= 0 || real_estatura <= 0) {
        cout << "\nLos datos no pueden tomar valores negativos o cero\n";
    }
    else {
        fijo_imc = real_peso / pow(real_estatura, 2);

        if (fijo_imc < 18.5) {
            cout << "\nEl sujeto pertenece a la categoria de bajo peso\n";
        }
        else {
            if (fijo_imc >= 18.5 && fijo_imc <= 24.9) {
                cout << "\nEl sujeto pertenece a la categoria de peso normal\n";
            }
            else {
                if (fijo_imc >= 25.0 && fijo_imc <= 29.9) {
                    cout << "\nEl sujeto pertenece a la categoria de sobrepeso\n";
                }
                else {
                    if (fijo_imc >= 30.0 && fijo_imc <= 34.9) {
                        cout << "\nEl sujeto pertenece a la categoria de Obesidad grado I\n";
                    }
                    else {
                        if (fijo_imc >= 35.0 && fijo_imc <= 39.9) {
                            cout << "\nEl sujeto pertenece a la categoria de Obesidad grado II\n";
                        }
                        else {
                            cout << "\nEl sujeto pertenece a la categoria de Obesidad grado III\n";
                        }
                    }
                }
            }
        }
    }

    return 0;
}
