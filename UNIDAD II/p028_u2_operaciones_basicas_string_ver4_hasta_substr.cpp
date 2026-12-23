#include <iostream>
#include <string>

using namespace std;

int main()
{
    std::cout << "Hello World" << endl;
    string cad_correo = "katerinebaldarrago@unap.edu.pe";

    cout << "Longitud: " << cad_correo.length() << endl;
    cout << "Primer Caracter: " << cad_correo[0] << endl;
    cout << "Ultimo Caracter: " << cad_correo[cad_correo.length() - 1] << endl;

    size_t num_pos = cad_correo.find('@');
    if (num_pos != string::npos) {
        string cad_usuario = cad_correo.substr(0, num_pos);
        string cad_dominio = cad_correo.substr(num_pos + 1);
        cout << "Usuario: " << cad_usuario << endl;
        cout << "Dominio: " << cad_dominio << endl;
    }

    return 0;
}