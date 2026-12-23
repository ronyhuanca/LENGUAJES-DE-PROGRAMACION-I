// Programa: Datos Personales
// Funcion : Solicita nombre, apellido y edad al usuario y los muestra formateados en pantalla (nombre completo y edad).
#include <iostream>
#include <string>
using namespace std;

int main() {
    string cad_nombre, cad_apellido;
    int num_edad;

    cout << "Ingresa tu nombre: ";
    cin >> cad_nombre;
    cout << "Ingresa tu apellido: ";
    cin >> cad_apellido;
    cout << "Ingresa tu edad: ";
    cin >> num_edad;

    cout << "Nombre completo: " << cad_nombre << " " << cad_apellido << endl;
    cout << "Edad: " << num_edad << " anios" << endl;

    return 0;
}
