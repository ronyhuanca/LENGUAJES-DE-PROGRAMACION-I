#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Variables globales para contar el trabajo de cada algoritmo
int num_comp_seleccion = 0, num_intc_seleccion = 0;
int num_comp_insercion = 0, num_intc_insercion = 0;

// Función auxiliar para imprimir vectores
void imprimirVector(const vector<int>& lista_v) {
    cout << "[ ";
    for (int num_x : lista_v) cout << num_x << " ";
    cout << "]";
}

// 1 y 4. ORDENAMIENTO POR SELECCIÓN (Mayor a Menor) + Métricas
vector<int> ordenamientoSeleccion(vector<int> lista_gastos) {
    int num_n = lista_gastos.size();
    num_comp_seleccion = 0; 
    num_intc_seleccion = 0;

    cout << "\n--- ORDENAMIENTO POR SELECCION ---" << endl;
    for (int i = 0; i < num_n - 1; i++) {
        int num_max_idx = i; // Suponemos que el actual es el máximo
        for (int j = i + 1; j < num_n; j++) {
            num_comp_seleccion++;
            if (lista_gastos[j] > lista_gastos[num_max_idx]) { // Buscamos el mayor
                num_max_idx = j;
            }
        }
        if (num_max_idx != i) {
            swap(lista_gastos[i], lista_gastos[num_max_idx]);
            num_intc_seleccion++;
            cout << "  Pasada " << i+1 << ": Intercambio -> ";
            imprimirVector(lista_gastos);
            cout << endl;
        } else {
            cout << "  Pasada " << i+1 << ": Sin intercambio -> ";
            imprimirVector(lista_gastos);
            cout << endl;
        }
    }
    return lista_gastos;
}

// 4. ORDENAMIENTO POR INSERCIÓN (Mayor a Menor) + Métricas (Para comparar)
void ordenamientoInsercion(vector<int> lista_gastos) {
    int num_n = lista_gastos.size();
    num_comp_insercion = 0; 
    num_intc_insercion = 0;
    
    for (int i = 1; i < num_n; i++) {
        int num_key = lista_gastos[i];
        int j = i - 1;
        num_comp_insercion++; // Comparación inicial del while
        while (j >= 0 && lista_gastos[j] < num_key) {
            lista_gastos[j + 1] = lista_gastos[j];
            j--;
            num_intc_insercion++;
            if (j >= 0) num_comp_insercion++; // Siguiente comparación
        }
        lista_gastos[j + 1] = num_key;
    }
}

// Función principal para procesar un escenario
void procesarEscenario(vector<int> lista_gastos_originales, string cad_nombre_escenario) {
    cout << "\n=======================================================" << endl;
    cout << "  ESCENARIO: " << cad_nombre_escenario << endl;
    cout << "  Gastos Originales: "; imprimirVector(lista_gastos_originales); cout << endl;
    cout << "=======================================================" << endl;

    vector<string> lista_dias = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};
    
    // 3. Búsqueda Secuencial del gasto más alto en la lista ORIGINAL
    int num_max_gasto = lista_gastos_originales[0];
    int num_pos_max = 0;
    for (int i = 1; i < lista_gastos_originales.size(); i++) {
        if (lista_gastos_originales[i] > num_max_gasto) {
            num_max_gasto = lista_gastos_originales[i];
            num_pos_max = i;
        }
    }
    cout << "-> Busqueda Secuencial: El gasto mas alto fue " << num_max_gasto << " el dia " << lista_dias[num_pos_max] << endl;

    // 1. Ordenamiento por Selección
    vector<int> lista_gastos_ordenados = ordenamientoSeleccion(lista_gastos_originales);
    
    cout << "\nRanking de Gastos (Mayor a Menor): "; imprimirVector(lista_gastos_ordenados); cout << endl;

    // 2. Total, Promedio y días por encima del promedio
    double real_total = 0;
    for (int num_g : lista_gastos_originales) real_total += num_g;
    double real_promedio = real_total / lista_gastos_originales.size();
    
    int num_dias_por_encima = 0;
    for (int num_g : lista_gastos_originales) {
        if (num_g > real_promedio) num_dias_por_encima++;
    }

    cout << "\n--- CALCULOS ---" << endl;
    cout << "  Total gastado: S/ " << real_total << endl;
    cout << "  Promedio diario: S/ " << fixed << setprecision(2) << real_promedio << endl;
    cout << "  Dias por encima del promedio: " << num_dias_por_encima << endl;

    // 4. Comparación de métricas
    ordenamientoInsercion(lista_gastos_originales); // Solo ejecutamos para obtener sus contadores

    cout << "\n--- COMPARACION DE METRICAS ---" << endl;
    cout << "  SELECCION -> Comparaciones: " << num_comp_seleccion << " | Intercambios: " << num_intc_seleccion << endl;
    cout << "  INSERCION -> Comparaciones: " << num_comp_insercion << " | Intercambios: " << num_intc_insercion << endl;
    if (num_comp_seleccion < num_comp_insercion) cout << "  * Seleccion hizo menos comparaciones en este escenario." << endl;
    else cout << "  * Insercion hizo menos comparaciones en este escenario." << endl;
}

int main() {
    // Escenario Original
    vector<int> lista_gastos = {12, 5, 20, 8, 15, 3, 10};
    procesarEscenario(lista_gastos, "CASO BASE (Desordenado)");

    // Escenario Extra 1: Ya ordenado (Mayor a menor)
    vector<int> lista_gastos_ordenados = {20, 15, 12, 10, 8, 5, 3};
    procesarEscenario(lista_gastos_ordenados, "ESCENARIO EXTRA 1 (Ya ordenado)");

    // Escenario Extra 2: Invertido (Menor a mayor)
    vector<int> lista_gastos_invertidos = {3, 5, 8, 10, 12, 15, 20};
    procesarEscenario(lista_gastos_invertidos, "ESCENARIO EXTRA 2 (Invertido)");

    return 0;
}