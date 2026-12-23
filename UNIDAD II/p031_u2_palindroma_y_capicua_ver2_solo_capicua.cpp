#include <iostream>
#include <string>

using namespace std;

int main() {
    string cad_numero, cad_limpia = "", cad_invertida = "";
    cout << "Escriba un numero: ";
    getline(cin, cad_numero);

    for (int i = 0; i < cad_numero.length(); i++) {
        if (cad_numero[i] != ' ') {
            cad_limpia += cad_numero[i];
        }
    }

    for (int i = cad_limpia.length() - 1; i >= 0; i--) {
        cad_invertida += cad_limpia[i];
    }

    if (cad_limpia == cad_invertida && cad_limpia != "") {
        cout << "Es capicua" << endl;
    } else {
        cout << "No es capicua" << endl;
    }

    return 0;
}