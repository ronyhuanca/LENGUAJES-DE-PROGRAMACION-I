#include <iostream>
#include <string>

using namespace std;

int main() {
    string cad_frase, cad_limpia = "", cad_invertida = "";
    cout << "Escriba una frase: ";
    getline(cin, cad_frase);

    for (int i = 0; i < cad_frase.length(); i++) {
        if (cad_frase[i] != ' ') {
            cad_limpia += tolower(cad_frase[i]);
        }
    }

    for (int i = cad_limpia.length() - 1; i >= 0; i--) {
        cad_invertida += cad_limpia[i];
    }

    if (cad_limpia == cad_invertida) {
        cout << "Es palindroma" << endl;
    } else {
        cout << "No es palindroma" << endl;
    }

    return 0;
}