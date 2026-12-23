#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

using namespace std;

int S(int num_n) {
    if (num_n < 10) {
        return num_n;
    }
    return S(S(num_n / 10) + (num_n % 10));
}

int trazaS(int num_n, int &dato_paso, const string &cad_origen_suma = "") {
    int num_paso_actual = ++dato_paso;

    string cad_llamada = "S(" + to_string(num_n) + ")";
    if (!cad_origen_suma.empty()) {
        cad_llamada += " <- " + cad_origen_suma;
    }

    if (num_n < 10) {
        string cad_que_hace = "Devuelve " + to_string(num_n);
        cout << left
             << setw(6) << num_paso_actual
             << setw(20) << cad_llamada
             << setw(10) << "Si"
             << setw(8) << "-"
             << setw(8) << "-"
             << setw(52) << cad_que_hace
             << num_n << "\n";
        return num_n;
    }

    int num_cociente = num_n / 10;
    int num_residuo = num_n % 10;

    ostringstream fich_desc;
    fich_desc << "S(S(" << num_cociente << ") + " << num_residuo
         << ") -> primero se resuelve lo de adentro: S(" << num_cociente << ")";

    cout << left
         << setw(6) << num_paso_actual
         << setw(20) << cad_llamada
         << setw(10) << "No"
         << setw(8) << num_cociente
         << setw(8) << num_residuo
         << setw(52) << fich_desc.str()
         << "Esperar\n";

    int num_val_interno = trazaS(num_cociente, dato_paso, "");

    int num_suma = num_val_interno + num_residuo;
    string cad_etiqueta = to_string(num_val_interno) + " + " + to_string(num_residuo);
    return trazaS(num_suma, dato_paso, cad_etiqueta);
}

int main() {
    int num_n;
    cout << "Ingresa un numero entero positivo: ";
    if (!(cin >> num_n) || num_n < 0) {
        cout << "Entrada invalida.\n";
        return 1;
    }

    cout << "\nPRUEBA DE ESCRITORIO\n";
    cout << left
         << setw(6) << "Paso"
         << setw(20) << "Llamada"
         << setw(10) << "n < 10?"
         << setw(8) << "n / 10"
         << setw(8) << "n % 10"
         << setw(52) << "Que hace?"
         << "Resultado\n";

    int num_paso = 0;
    int num_resultado = trazaS(num_n, num_paso);

    cout << "Resultado final de S(" << num_n << ") = " << num_resultado << " (Pasos: " << num_paso << ")\n";

    return 0;
}