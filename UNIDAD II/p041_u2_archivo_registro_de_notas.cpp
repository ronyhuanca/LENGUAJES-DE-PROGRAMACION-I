#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>
#include <cstdio>
#include <cctype>
#include <vector>

using namespace std;

const string fijo_archivo = "notas.txt";
const double fijo_nota_aprobatoria = 10.5;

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

// Pide los datos de un alumno y devuelve la fila con formato
string pedirRegistro() {
    string cad_nombres  = leerTexto("Nombres: ");
    string cad_a_paterno = leerTexto("A. Paterno: ");
    string cad_a_materno = leerTexto("A. Materno: ");
    int num_edad        = leerEntero("Edad: ", 1, 120);
    double real_nota     = leerNumero("Nota (0 a 20): ", 0, 20);

    // substr recorta textos largos para no desalinear las columnas
    stringstream fich_fila;
    fich_fila << left << setw(20) << cad_nombres.substr(0, 19)
         << setw(15) << cad_a_paterno.substr(0, 14)
         << setw(15) << cad_a_materno.substr(0, 14)
         << setw(8)  << num_edad
         << setw(8)  << real_nota;
    return fich_fila.str();
}

void ingresarRegistros(ofstream &fich_archivo) {
    int num_cantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= num_cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        fich_archivo << pedirRegistro() << endl;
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

// Carga solo los registros (salta las 2 lineas de cabecera)
vector<string> cargarRegistros() {
    vector<string> lista_registros;
    ifstream fich_archivo(fijo_archivo);
    string cad_linea;
    int num_numero = 0;
    while (getline(fich_archivo, cad_linea))
        if (++num_numero > 2 && !cad_linea.empty())
            lista_registros.push_back(cad_linea);
    return lista_registros;
}

// Reescribe el archivo usando uno temporal, para no perder datos si falla
bool guardarRegistros(const vector<string> &lista_registros) {
    const string fijo_temporal = "notas.tmp";
    ofstream fich_archivo(fijo_temporal);
    if (!fich_archivo)
        return false;
    escribirCabecera(fich_archivo);
    for (size_t i = 0; i < lista_registros.size(); i++)
        fich_archivo << lista_registros[i] << endl;
    fich_archivo.close();
    if (!fich_archivo)
        return false;
    remove(fijo_archivo.c_str());
    return rename(fijo_temporal.c_str(), fijo_archivo.c_str()) == 0;
}

// Muestra los registros numerados y devuelve la posicion elegida (-1 = cancelar)
int elegirRegistro(const vector<string> &lista_registros) {
    if (lista_registros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return -1;
    }
    cout << endl;
    for (size_t i = 0; i < lista_registros.size(); i++)
        cout << setw(4) << right << i + 1 << ". " << lista_registros[i] << endl;
    return leerEntero("Numero de registro (0 para cancelar): ",
                      0, static_cast<int>(lista_registros.size())) - 1;
}

void borrarRegistro() {
    vector<string> lista_registros = cargarRegistros();
    int num_pos = elegirRegistro(lista_registros);
    if (num_pos < 0)
        return;

    cout << lista_registros[num_pos] << endl;
    string cad_r = leerLinea("Borrar este registro? (s/n): ");
    if (cad_r != "s" && cad_r != "S") {
        cout << "Operacion cancelada" << endl;
        return;
    }
    lista_registros.erase(lista_registros.begin() + num_pos);
    cout << (guardarRegistros(lista_registros) ? "Registro borrado"
                                         : "No se pudo guardar el archivo") << endl;
}

void modificarRegistro() {
    vector<string> lista_registros = cargarRegistros();
    int num_pos = elegirRegistro(lista_registros);
    if (num_pos < 0)
        return;

    cout << "\nIngresa los nuevos datos" << endl;
    lista_registros[num_pos] = pedirRegistro();
    cout << (guardarRegistros(lista_registros) ? "Registro modificado"
                                         : "No se pudo guardar el archivo") << endl;
}

string aMinusculas(string cad_texto) {
    for (size_t i = 0; i < cad_texto.size(); i++)
        cad_texto[i] = tolower(static_cast<unsigned char>(cad_texto[i]));
    return cad_texto;
}

// Busca por nombre o apellido, sin distinguir mayusculas
void buscarRegistro() {
    vector<string> lista_registros = cargarRegistros();
    if (lista_registros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    string cad_buscado = aMinusculas(leerTexto("Nombre o apellido a buscar: "));
    int num_encontrados = 0;
    for (size_t i = 0; i < lista_registros.size(); i++) {
        // los primeros 50 caracteres son nombres y apellidos
        if (aMinusculas(lista_registros[i].substr(0, 50)).find(cad_buscado) != string::npos) {
            cout << lista_registros[i] << endl;
            num_encontrados++;
        }
    }
    cout << "Coincidencias: " << num_encontrados << endl;
}

// Promedio, nota mayor, nota menor y aprobados
void mostrarEstadisticas() {
    vector<string> lista_registros = cargarRegistros();
    double real_suma = 0, real_mayor = 0, real_menor = 20;
    int num_total = 0, num_aprobados = 0;

    for (size_t i = 0; i < lista_registros.size(); i++) {
        if (lista_registros[i].size() <= 58)
            continue;
        double real_nota = atof(lista_registros[i].substr(58).c_str());
        real_suma += real_nota;
        if (real_nota > real_mayor) real_mayor = real_nota;
        if (real_nota < real_menor) real_menor = real_nota;
        if (real_nota >= fijo_nota_aprobatoria) num_aprobados++;
        num_total++;
    }
    if (num_total == 0) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    cout << "\nAlumnos:      " << num_total
         << "\nPromedio:     " << real_suma / num_total
         << "\nNota mayor:   " << real_mayor
         << "\nNota menor:   " << real_menor
         << "\nAprobados:    " << num_aprobados
         << "\nDesaprobados: " << num_total - num_aprobados << endl;
}

int main() {
    int num_opcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Borrar registro" << endl;
        cout << "5. Modificar registro" << endl;
        cout << "6. Buscar registro" << endl;
        cout << "7. Estadisticas" << endl;
        cout << "8. Salir" << endl;
        num_opcion = leerEntero("Elige una opcion: ", 1, 8);

        switch (num_opcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: borrarRegistro();      break;
            case 5: modificarRegistro();   break;
            case 6: buscarRegistro();      break;
            case 7: mostrarEstadisticas(); break;
            case 8: cout << "Hasta luego" << endl; break;
        }
    } while (num_opcion != 8);

    return 0;
}