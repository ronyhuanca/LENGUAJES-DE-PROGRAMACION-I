#include <iostream>
#include <string>

using namespace std;

int main() {
    cout << "OPERACIONES BASICAS" << endl;
    string cad_correo = "liciachurata@unap.edu.pe";
    cout << "Longitud: " << cad_correo.length() << endl;
    cout << "Primer caracter: " << cad_correo[0] << endl;
    cout << "Ultimo caracter: " << cad_correo[cad_correo.length() - 1] << endl;

    size_t num_pos = cad_correo.find('@');
    if (num_pos != string::npos) {
        string cad_usuario = cad_correo.substr(0, num_pos);
        string cad_dominio = cad_correo.substr(num_pos + 1);
        cout << "Usuario: " << cad_usuario << endl;
        cout << "Dominio: " << cad_dominio << endl;
    }

    string cad_saludo = "Hola";
    cad_saludo = cad_saludo + ", " + "mundo";
    cad_saludo += "!";
    cout << cad_saludo << endl;
    
    string cad_frase = "Me gusta Python";
    cad_frase.replace(cad_frase.find("Python"),6, "C++");
    cout << cad_frase << endl;
    
    cad_frase.insert(9, "mucho ");
    cout << cad_frase << endl;
    
    cad_frase.erase(9,6);
    cout << cad_frase << endl;

    return 0;
}