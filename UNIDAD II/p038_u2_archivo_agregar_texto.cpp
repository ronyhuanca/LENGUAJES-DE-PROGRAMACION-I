#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream fich_salida("datoswii.txt", ios::app);
    if (!fich_salida) {
        cout << "Error";
        return 1;
    }
    fich_salida << "Katerine Angela" << endl;
    fich_salida.close();

    return 0;
}