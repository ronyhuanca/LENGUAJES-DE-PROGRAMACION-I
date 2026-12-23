#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>

using namespace std;

const string fijo_archivo = "notas.txt";

// Lee una linea completa; si se cierra la entrada, termina el programa
string leerLinea(const string &cad_mensaje) {
    string cad_texto;
    cout << cad_mensaje;
    if (!getline(cin, cad_texto)) {
        cout << endl;
        exit(0);
    }
    return cad_texto;
}

// Pide un texto no vacio
string leerTexto(const string &cad_mensaje) {
    string cad_texto;
    do {
        cad_texto = leerLinea(cad_mensaje);
    } while (cad_texto.empty());
    return cad_texto;
}

// Pide un numero dentro de un rango
double leerNumero(const string &cad_mensaje, double real_minimo, double real_maximo) {
    while (true) {
        stringstream fich_ss(leerLinea(cad_mensaje));
        double real_valor;
        char letra_sobra;
        if (fich_ss >> real_valor && !(fich_ss >> letra_sobra) && real_valor >= real_minimo && real_valor <= real_maximo)
            return real_valor;
        cout << "Dato no valido. Ingresa un valor entre "
             << real_minimo << " y " << real_maximo << endl;
    }
}

// Pide un numero entero dentro de un rango
int leerEntero(const string &cad_mensaje, int num_minimo, int num_maximo) {
    while (true) {
        double real_valor = leerNumero(cad_mensaje, num_minimo, num_maximo);
        if (real_valor == static_cast<int>(real_valor))
            return static_cast<int>(real_valor);
        cout << "Debe ser un numero entero" << endl;
    }
}

bool tieneDatos() {
    ifstream fich_archivo(fijo_archivo);
    return fich_archivo && fich_archivo.peek() != ifstream::traits_type::eof();
}

void escribirCabecera(ofstream &fich_archivo) {
    fich_archivo << left << setw(20) << "Nombres"
            << setw(15) << "A. Paterno"
            << setw(15) << "A. Materno"
            << setw(8)  << "Edad"
            << setw(8)  << "Nota" << endl;
    fich_archivo << string(66, '-') << endl;
}

void ingresarRegistros(ofstream &fich_archivo) {
    int num_cantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= num_cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        string cad_nombres  = leerTexto("Nombres: ");
        string cad_a_paterno = leerTexto("A. Paterno: ");
        string cad_a_materno = leerTexto("A. Materno: ");
        int num_edad        = leerEntero("Edad: ", 1, 120);
        double real_nota     = leerNumero("Nota (0 a 20): ", 0, 20);

        // substr recorta textos largos para no desalinear las columnas
        fich_archivo << left << setw(20) << cad_nombres.substr(0, 19)
                << setw(15) << cad_a_paterno.substr(0, 14)
                << setw(15) << cad_a_materno.substr(0, 14)
                << setw(8)  << num_edad
                << setw(8)  << real_nota << endl;
    }
    cout << "\nRegistros guardados en " << fijo_archivo << endl;
}

// Crea el archivo desde cero
void escribirArchivo() {
    if (tieneDatos()) {
        string cad_r = leerLinea("Se borraran los registros anteriores. Continuar? (s/n): ");
        if (cad_r != "s" && cad_r != "S") {
            cout << "Operacion cancelada" << endl;
            return;
        }
    }

    ofstream fich_archivo(fijo_archivo);
    if (!fich_archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    escribirCabecera(fich_archivo);
    ingresarRegistros(fich_archivo);
}

// Muestra el contenido del archivo
void leerArchivo() {
    ifstream fich_archivo(fijo_archivo);
    if (!fich_archivo || !tieneDatos()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }

    cout << "\n--- Contenido de " << fijo_archivo << " ---\n" << endl;
    string cad_linea;
    while (getline(fich_archivo, cad_linea))
        cout << cad_linea << endl;
}

// Agrega registros al final sin borrar los anteriores
void agregarRegistros() {
    bool es_existe = tieneDatos();

    ofstream fich_archivo(fijo_archivo, ios::app);
    if (!fich_archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    if (!es_existe)
        escribirCabecera(fich_archivo);
    ingresarRegistros(fich_archivo);
}

int main() {
    int num_opcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Salir" << endl;
        num_opcion = leerEntero("Elige una opcion: ", 1, 4);

        switch (num_opcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: cout << "Hasta luego" << endl; break;
        }
    } while (num_opcion != 4);

    return 0;
}