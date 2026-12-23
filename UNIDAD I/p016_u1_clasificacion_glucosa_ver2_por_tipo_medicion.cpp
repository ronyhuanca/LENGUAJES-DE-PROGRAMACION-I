// Programa: Clasificador de Glucosa en Sangre (version por tipo de medicion)
// Funcion : Solicita el tipo de medicion (ayunas, aleatoria o postprandial) y el nivel de glucosa, y lo clasifica con rangos distintos para cada tipo usando switch externo e if/else if internos, mostrando el resultado al final.
#include <iostream>
#include <string>
using namespace std;

int main() {
    double real_glucosa;
    int num_opcion;
    string cad_tipo_texto, cad_resultado;

    cout << "=== Clasificador de Glucosa en Sangre ===\n\n";
    cout << "Tipo de medicion:\n";
    cout << "1. En ayunas\n";
    cout << "2. Aleatoria\n";
    cout << "3. Postprandial (2h despues de comer)\n";
    cout << "Seleccione una opcion: ";
    cin >> num_opcion;

    cout << "Ingrese el valor de glucosa (mg/dL): ";
    cin >> real_glucosa;

    switch (num_opcion) {
        case 1:
            cad_tipo_texto = "Ayunas";
            if (real_glucosa < 70) cad_resultado = "Hipoglucemia";
            else if (real_glucosa <= 99) cad_resultado = "Normal";
            else if (real_glucosa >= 100 && real_glucosa <= 125) cad_resultado = "Prediabetes (glucosa en ayunas alterada)";
            else cad_resultado = "Diabetes";
            break;

        case 2:
            cad_tipo_texto = "Aleatoria";
            if (real_glucosa < 70) cad_resultado = "Hipoglucemia";
            else if (real_glucosa <= 139) cad_resultado = "Normal";
            else if (real_glucosa >= 140 && real_glucosa <= 199) cad_resultado = "Riesgo elevado / posible prediabetes";
            else cad_resultado = "Diabetes (requiere confirmacion)";
            break;

        case 3:
            cad_tipo_texto = "Postprandial";
            if (real_glucosa < 70) cad_resultado = "Hipoglucemia";
            else if (real_glucosa <= 139) cad_resultado = "Normal";
            else if (real_glucosa >= 140 && real_glucosa <= 199) cad_resultado = "Prediabetes (intolerancia a la glucosa)";
            else cad_resultado = "Diabetes";
            break;

        default:
            cout << "Opcion invalida.\n";
            return 1;
    }

    cout << "\n--- Resultado ---\n";
    cout << "Tipo de medicion: " << cad_tipo_texto << "\n";
    cout << "Glucosa: " << real_glucosa << " mg/dL\n";
    cout << "Clasificacion: " << cad_resultado << "\n";
    cout << "\nNota: Rangos de referencia generales, no sustituyen diagnostico medico.\n";

    return 0;
}
