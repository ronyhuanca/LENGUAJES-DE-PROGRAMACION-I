// [CORREGIDO] las variables 'nom', 'pat' y 'mat' no existian; se usan nombre, apPaterno y apMaterno (no compilaba)
#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char lista_nombre[30];
    char lista_ap_paterno[30];
    char lista_ap_materno[30];
    double real_nota;

    cout << "Nombre: ";
    cin.getline(lista_nombre, 30);

    cout << "Apellido paterno: ";
    cin.getline(lista_ap_paterno, 30);

    cout << "Apellido materno: ";
    cin.getline(lista_ap_materno, 30);

    cout << "Nota: ";
    cin >> real_nota;

    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\n";
    cout << lista_nombre << "\t\t" << lista_ap_paterno << "\t\t" << lista_ap_materno << "\t\t" << real_nota << "\n";

    return 0;
}