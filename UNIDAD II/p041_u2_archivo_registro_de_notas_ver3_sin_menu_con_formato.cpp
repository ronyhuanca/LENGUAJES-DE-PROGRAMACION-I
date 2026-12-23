#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>

using namespace std;

int main() {
    int num_cantidad;
    cout << "Cuantos registros deseas guardar?: ";
    cin >> num_cantidad;
    cin.ignore();

    ofstream fich_archivo("notas.txt");
    if (!fich_archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string cad_nombres, cad_a_paterno, cad_a_materno;
    int num_edad;
    double real_nota;

    // Escribimos la cabecera alineada en notas.txt
    fich_archivo << left << setw(15) << "Nombres"
            << left << setw(15) << "A. paterno"
            << left << setw(15) << "A. Materno"
            << left << setw(8)  << "Edad"
            << left << setw(8)  << "Nota" << endl;
    fich_archivo << "-------------------------------------------------------------" << endl;

    for (int i = 1; i <= num_cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        cout << "Nombres: ";
        getline(cin, cad_nombres);
        cout << "A. paterno: ";
        getline(cin, cad_a_paterno);
        cout << "A. Materno: ";
        getline(cin, cad_a_materno);
        cout << "Edad: ";
        cin >> num_edad;
        cout << "Nota: ";
        cin >> real_nota;
        cin.ignore();

        fich_archivo << left << setw(15) << cad_nombres
                << left << setw(15) << cad_a_paterno
                << left << setw(15) << cad_a_materno
                << left << setw(8)  << num_edad
                << left << setw(8)  << real_nota << endl;
    }

    fich_archivo.close();

    // Leer e imprimir en consola tal como quedo guardado en notas.txt
    ifstream fich_lectura("notas.txt");
    if (!fich_lectura) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string cad_linea;
    cout << "\n--- Contenido guardado en notas.txt ---\n" << endl;
    while (getline(fich_lectura, cad_linea)) {
        cout << cad_linea << endl;
    }

    fich_lectura.close();
    return 0;
}