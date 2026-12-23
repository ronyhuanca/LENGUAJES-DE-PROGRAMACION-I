#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char lista_nombre[30];
    char lista_apellido_paterno[30];
    char lista_apellido_materno[30];
    double real_nota;
    int num_edad;

    cout << "Nombre: ";
    cin.getline(lista_nombre, 30);

    cout << "Apellido paterno: ";
    cin.getline(lista_apellido_paterno, 30);

    cout << "Apellido materno: ";
    cin.getline(lista_apellido_materno, 30);

    cout << "Nota: ";
    cin >> real_nota;

 	cout << "Edad: ";
    cin >> num_edad;
    
    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\t\tEdad\n";
    cout << lista_nombre << "\t" << lista_apellido_paterno << "\t" << lista_apellido_materno << "\t" << real_nota << "\t\t" << num_edad << "\n";

    return 0;
}