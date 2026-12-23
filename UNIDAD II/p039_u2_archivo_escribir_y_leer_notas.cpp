#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    ofstream fich_salida("notas.txt");
    if (!fich_salida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    fich_salida << "Lidia 20" << endl;
    fich_salida << "Juan Carlos 19" << endl;
    fich_salida << "Leo 16" << endl;
    fich_salida.close();

    ifstream fich_entrada("notas.txt");
    if (!fich_entrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string cad_linea;
    int num_num_lin = 1;
    while (getline(fich_entrada, cad_linea)) {
        cout << "Linea " << num_num_lin << ": " << cad_linea << endl;
        num_num_lin++;
    }

    fich_entrada.close();
    return 0;
}