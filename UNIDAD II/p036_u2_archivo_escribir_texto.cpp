#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream fich_salida("datos.txt");
    if (!fich_salida) {
        cout << "Error";
        return 1;
    }
    fich_salida << "Hola mundo" << endl;
    fich_salida.close();

    return 0;
}