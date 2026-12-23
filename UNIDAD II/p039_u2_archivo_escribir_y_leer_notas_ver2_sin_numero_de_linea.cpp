#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ofstream fich_salida("notas.txt");
    if (!fich_salida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    fich_salida << "Licia 20" << endl;
    fich_salida << "Juan Carlos 19" << endl;
    fich_salida << "Jose 15" << endl;
    fich_salida.close();

    // Leer el archivo linea por linea
    ifstream fich_entrada("notas.txt");
    string cad_linea;
    if (!fich_entrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    while (getline(fich_entrada, cad_linea)) {
        cout << cad_linea << endl;
    }
    fich_entrada.close();

    return 0;
}