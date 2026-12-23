#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Función auxiliar para imprimir el arreglo de forma bonita
string vectorToString(const vector<int>& lista_v) {
    string cad_s = "[ ";
    for (size_t i = 0; i < lista_v.size(); ++i) {
        cad_s += to_string(lista_v[i]);
        if (i < lista_v.size() - 1) cad_s += ", ";
    }
    cad_s += " ]";
    return cad_s;
}

// Función que ejecuta el método de la burbuja con bandera y muestra la tabla
void ejecutarBurbuja(vector<int> lista_notas, string cad_nombre_escenario) {
    int num_n = lista_notas.size();
    bool es_hubo_cambio;
    int num_comparaciones_totales = 0;
    int num_intercambios_totales = 0;
    int num_pasadas = 0;

    cout << "\n================================================================" << endl;
    cout << "  ESCENARIO: " << cad_nombre_escenario << endl;
    cout << "  Arreglo Inicial: " << vectorToString(lista_notas) << endl;
    cout << "================================================================" << endl;

    for (int i = 0; i < num_n - 1; i++) {
        es_hubo_cambio = false;
        num_pasadas++;
        
        // Imprimir cabecera de la pasada
        cout << "\n--- PASADA " << num_pasadas << " (i = " << i << ") ---" << endl;
        cout << "| J | Comparacion | ¿Cambio? | Arreglo Resultante                 | Interc. Acum. |" << endl;
        cout << "|---|-------------|----------|------------------------------------|---------------|" << endl;

        for (int j = 0; j < num_n - 1 - i; j++) {
            num_comparaciones_totales++;
            bool es_cambio_en_esta_comparacion = false;
            string cad_texto_comparacion = to_string(lista_notas[j]) + " vs " + to_string(lista_notas[j+1]);
            
            // Condición: Ordenar de MAYOR a MENOR
            if (lista_notas[j] < lista_notas[j + 1]) {
                // Intercambio
                int num_temp = lista_notas[j];
                lista_notas[j] = lista_notas[j + 1];
                lista_notas[j + 1] = num_temp;
                es_hubo_cambio = true;
                es_cambio_en_esta_comparacion = true;
                num_intercambios_totales++;
            }

            // Imprimir fila de la tabla
            cout << "| " << j << " | " << setw(11) << left << cad_texto_comparacion 
                 << " | " << (es_cambio_en_esta_comparacion ? "   SI   " : "   NO   ") 
                 << " | " << setw(34) << left << vectorToString(lista_notas) 
                 << " | " << setw(13) << left << num_intercambios_totales << " |" << endl;
        }

        cout << "-------------------------------------------------------------------------------------------------" << endl;
        cout << "  Fin de Pasada " << num_pasadas << ". Arreglo: " << vectorToString(lista_notas) << endl;

        // Verificación de la bandera
        if (!es_hubo_cambio) {
            cout << "  [!] BANDERA: No hubo cambios en esta pasada. El arreglo ya esta ordenado." << endl;
            cout << "  [!] El algoritmo se DETIENE aqui para ahorrar trabajo." << endl;
            break;
        } else {
            cout << "  [>] BANDERA: Hubo cambios. Continuamos a la siguiente pasada." << endl;
        }
    }

    // --- CÁLCULOS FINALES ---
    double real_suma = 0;
    int num_aprobados = 0;
    for (int num_nota : lista_notas) {
        real_suma += num_nota;
        if (num_nota >= 11) num_aprobados++;
    }
    double real_promedio = real_suma / num_n;

    // --- MOSTRAR RESULTADOS ---
    cout << "\n================= RESULTADOS DEL RANKING =================" << endl;
    cout << " Ranking Final (Mayor a Menor): " << vectorToString(lista_notas) << endl;
    cout << " Promedio del salon: " << fixed << setprecision(2) << real_promedio << endl;
    cout << " Cantidad de aprobados (>= 11): " << num_aprobados << endl;
    cout << "\n================= METRICAS DE TRABAJO ====================" << endl;
    cout << " Comparaciones totales: " << num_comparaciones_totales << endl;
    cout << " Intercambios totales : " << num_intercambios_totales << endl;
    cout << " Pasadas realizadas   : " << num_pasadas << endl;
    cout << "==========================================================\n" << endl;
}

int main() {
    // ESCENARIO 1: Caso Base (Desordenado)
    vector<int> lista_notas_base = {12, 17, 9, 15, 20, 11, 14, 8};
    ejecutarBurbuja(lista_notas_base, "CASO BASE (Desordenado)");

    // ESCENARIO 2: Mejor Caso (Ya ordenado de mayor a menor)
    vector<int> lista_notas_mejor_caso = {20, 17, 15, 14, 12, 11, 9, 8};
    ejecutarBurbuja(lista_notas_mejor_caso, "MEJOR CASO (Ya ordenado)");

    // ESCENARIO 3: Peor Caso (Ordenado al revés: de menor a mayor)
    vector<int> lista_notas_peor_caso = {8, 9, 11, 12, 14, 15, 17, 20};
    ejecutarBurbuja(lista_notas_peor_caso, "PEOR CASO (Al revés)");

    return 0;
}