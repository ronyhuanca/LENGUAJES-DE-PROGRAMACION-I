#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char lista_nombre[30];
    char lista_apellido[30];
    char lista_completo[60];

    cout << "Nombre: ";
    cin.getline(lista_nombre, 30); // lee hasta 29 caracteres + '\0'
    cout << "Apellido: ";
    cin.getline(lista_apellido, 30);

    cout << "Tu nombre tiene " << strlen(lista_nombre) << " letras" << endl;

    strcpy(lista_completo, lista_nombre);      // completo = nombre
    strcat(lista_completo, " ");          // completo = completo + " "
    strcat(lista_completo, lista_apellido);     // completo = completo + apellido
    cout << "Nombre completo: " << lista_completo << endl;

    if (strcmp(lista_nombre, "Edith") == 0)
        cout << "Hola, Edith!" << endl;
    else
        cout << "No eres Edith" << endl;

    return 0;
}
