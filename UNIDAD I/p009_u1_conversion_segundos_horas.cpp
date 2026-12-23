// Programa: Conversion de Segundos a Horas, Minutos y Segundos
// Funcion : Solicita una cantidad de segundos y los convierte a horas, minutos y segundos restantes, mostrando el resultado desglosado.
#include <iostream>
using namespace std;

int main() {
    int num_segundos_totales, num_horas, num_minutos, num_segundos;

    cout << "Ingrese la cantidad de segundos: ";
    cin >> num_segundos_totales;

    num_horas = num_segundos_totales / 3600;
    num_minutos = (num_segundos_totales % 3600) / 60;
    num_segundos = num_segundos_totales % 60;

    cout << "Equivale a: " << num_horas << " horas, "
         << num_minutos << " minutos y "
         << num_segundos << " segundos" << endl;

    return 0;
}
