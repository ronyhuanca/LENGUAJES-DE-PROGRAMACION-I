#include <iostream>
#include <string>
#include <vector>
#include <cctype>
#include <algorithm>

using namespace std;

bool esPalindromoTexto(const string& cad_texto) {
    string cad_limpio;

    for (unsigned char dato_c : cad_texto) {
        if (isalnum(dato_c)) {
            cad_limpio += static_cast<char>(tolower(dato_c));
        }
    }

    string cad_invertido = cad_limpio;
    reverse(cad_invertido.begin(), cad_invertido.end());

    return !cad_limpio.empty() && cad_limpio == cad_invertido;
}

bool esNumeroCapicua(const string& cad_digitos) {
    if (cad_digitos.empty()) return false;
    string cad_inv = cad_digitos;
    reverse(cad_inv.begin(), cad_inv.end());
    return cad_digitos == cad_inv;
}

vector<string> obtenerCapicuas(const string& cad_texto) {
    vector<string> lista_capicuas;
    string cad_actual;

    for (unsigned char dato_c : cad_texto) {
        if (isdigit(dato_c)) {
            cad_actual += static_cast<char>(dato_c);
        } else {
            if (!cad_actual.empty()) {
                if (esNumeroCapicua(cad_actual)) {
                    lista_capicuas.push_back(cad_actual);
                }
                cad_actual.clear();
            }
        }
    }

    // Revisar si el texto terminó con un número
    if (!cad_actual.empty() && esNumeroCapicua(cad_actual)) {
        lista_capicuas.push_back(cad_actual);
    }

    return lista_capicuas;
}

int main() {
    string cad_texto;
    cout << "Escriba un texto (puede incluir palabras y numeros): ";
    getline(cin, cad_texto);

    if (esPalindromoTexto(cad_texto)) {
        cout << "El texto completo ES un palindromo.\n";
    } else {
        cout << "El texto completo NO es un palindromo.\n";
    }

    vector<string> lista_capicuas = obtenerCapicuas(cad_texto);
    if (!lista_capicuas.empty()) {
        cout << "Numeros capicua encontrados: ";
        for (size_t i = 0; i < lista_capicuas.size(); ++i) {
            cout << lista_capicuas[i] << (i + 1 < lista_capicuas.size() ? ", " : "\n");
        }
    } else {
        cout << "No se encontraron numeros capicua.\n";
    }

    return 0;
}