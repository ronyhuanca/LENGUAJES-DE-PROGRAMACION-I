#include <iostream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    string cad_nombre;
    int num_edad;

    cout << "Ingresa tu edad : ";
    cin >> num_edad;

    cout << "Ingresa tu nombre completo : ";
    getline(cin >> ws, cad_nombre);

    cout << "Hola " << cad_nombre << " tienes " << num_edad << " años" << endl;

    return 0;
}