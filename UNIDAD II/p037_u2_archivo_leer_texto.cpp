#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ifstream fich_entrada("datos.txt");
    string cad_linea;
    if (!fich_entrada) {
        cout << "Error";
        return 1;
    }
    while (getline(fich_entrada, cad_linea)) {
        cout << cad_linea << endl;
    }
    fich_entrada.close();

    return 0;
}