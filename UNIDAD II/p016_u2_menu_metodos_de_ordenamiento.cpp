#include <iostream>
#include <vector>
using namespace std;

// ---------- Utilidades ----------
void mostrar(const vector<int> &lista_v) {
    cout << "[";
    for (size_t k = 0; k < lista_v.size(); k++) {
        cout << lista_v[k];
        if (k + 1 < lista_v.size()) cout << ", ";
    }
    cout << "]";
}

void intercambiar(int &dato_a, int &dato_b) {
    int num_aux = dato_a;
    dato_a = dato_b;
    dato_b = num_aux;
}

vector<int> ingresarDatos() {
    int num_n;
    do {
        cout << "Cantidad de valores (minimo 2): ";
        cin >> num_n;
    } while (num_n < 2);
    vector<int> lista_v(num_n);
    for (int i = 0; i < num_n; i++) {
        cout << "  Valor [" << i << "]: ";
        cin >> lista_v[i];
    }
    return lista_v;
}

// ---------- 1. Seleccion ----------
void seleccion(vector<int> lista_d) {
    int num_n = lista_d.size();
    cout << "\n=== ORDENAMIENTO POR SELECCION ===\n";
    cout << "Arreglo inicial: "; mostrar(lista_d); cout << endl;
    for (int i = 0; i < num_n - 1; i++) {
        int num_menor = i;
        cout << "\nPasada " << i + 1 << ": posicion i = " << i
             << ", menor = datos[" << num_menor << "] = " << lista_d[num_menor] << endl;
        for (int j = i + 1; j < num_n; j++) {
            cout << "   j = " << j << " : " << lista_d[j] << " < " << lista_d[num_menor] << "? ";
            if (lista_d[j] < lista_d[num_menor]) {
                num_menor = j;
                cout << "Si -> nuevo menor en posicion " << num_menor << endl;
            } else {
                cout << "No" << endl;
            }
        }
        if (num_menor != i) {
            cout << "   Intercambio datos[" << i << "] <-> datos[" << num_menor << "]: "
                 << lista_d[i] << " <-> " << lista_d[num_menor] << endl;
            intercambiar(lista_d[i], lista_d[num_menor]);
        } else {
            cout << "   El menor ya esta en su posicion, sin intercambio" << endl;
        }
        cout << "   Resultado: "; mostrar(lista_d); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(lista_d); cout << endl;
}

// ---------- 2. Burbuja ----------
void burbuja(vector<int> lista_d) {
    int num_n = lista_d.size();
    cout << "\n=== ORDENAMIENTO BURBUJA ===\n";
    cout << "Arreglo inicial: "; mostrar(lista_d); cout << endl;
    for (int num_pasada = 1; num_pasada < num_n; num_pasada++) {
        cout << "\nPasada " << num_pasada << ":" << endl;
        bool es_hubo_cambio = false;
        for (int j = 0; j < num_n - num_pasada; j++) {
            cout << "   j = " << j << " : " << lista_d[j] << " > " << lista_d[j + 1] << "? ";
            if (lista_d[j] > lista_d[j + 1]) {
                cout << "Si -> intercambio datos[" << j << "] <-> datos[" << j + 1 << "]" << endl;
                intercambiar(lista_d[j], lista_d[j + 1]);
                es_hubo_cambio = true;
            } else {
                cout << "No" << endl;
            }
        }
        cout << "   Resultado: "; mostrar(lista_d); cout << endl;
        if (!es_hubo_cambio) {
            cout << "   No hubo intercambios, el arreglo ya esta ordenado." << endl;
            break;
        }
    }
    cout << "\nArreglo ordenado: "; mostrar(lista_d); cout << endl;
}

// ---------- 3. Insercion ----------
void insercion(vector<int> lista_d) {
    int num_n = lista_d.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION ===\n";
    cout << "Arreglo inicial: "; mostrar(lista_d); cout << endl;
    for (int i = 1; i < num_n; i++) {
        int num_clave = lista_d[i];
        int j = i - 1;
        cout << "\nPasada " << i << ": clave = datos[" << i << "] = " << num_clave << endl;
        while (j >= 0) {
            cout << "   j = " << j << " : " << lista_d[j] << " > " << num_clave << "? ";
            if (lista_d[j] > num_clave) {
                cout << "Si -> desplazo " << lista_d[j] << " a la posicion " << j + 1 << endl;
                lista_d[j + 1] = lista_d[j];
                j--;
            } else {
                cout << "No" << endl;
                break;
            }
        }
        lista_d[j + 1] = num_clave;
        cout << "   Inserto " << num_clave << " en la posicion " << j + 1 << endl;
        cout << "   Resultado: "; mostrar(lista_d); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(lista_d); cout << endl;
}

// ---------- 4. Insercion con incremento (Shell) ----------
void insercionIncremento(vector<int> lista_d) {
    int num_n = lista_d.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION CON INCREMENTO (SHELL) ===\n";
    cout << "Arreglo inicial: "; mostrar(lista_d); cout << endl;
    int num_ronda = 0;
    for (int num_inc = num_n / 2; num_inc > 0; num_inc /= 2) {
        num_ronda++;
        cout << "\n--- Ronda " << num_ronda << ": incremento = " << num_inc << " ---" << endl;
        for (int i = num_inc; i < num_n; i++) {
            int num_clave = lista_d[i];
            int j = i;
            cout << "  i = " << i << ": clave = " << num_clave << endl;
            while (j >= num_inc) {
                cout << "     comparo datos[" << j - num_inc << "] = " << lista_d[j - num_inc]
                     << " > " << num_clave << "? ";
                if (lista_d[j - num_inc] > num_clave) {
                    cout << "Si -> desplazo " << lista_d[j - num_inc] << " a la posicion " << j << endl;
                    lista_d[j] = lista_d[j - num_inc];
                    j -= num_inc;
                } else {
                    cout << "No" << endl;
                    break;
                }
            }
            lista_d[j] = num_clave;
            cout << "     Inserto " << num_clave << " en la posicion " << j << " -> ";
            mostrar(lista_d); cout << endl;
        }
        cout << "  Resultado de la ronda: "; mostrar(lista_d); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(lista_d); cout << endl;
}

// ---------- 5. Quick sort ----------
int num_contador_particion = 0;

int particion(vector<int> &lista_d, int num_inicio, int num_fin) {
    num_contador_particion++;
    int num_pivote = lista_d[num_fin];
    int i = num_inicio - 1;
    cout << "\nParticion " << num_contador_particion << ": tramo [" << num_inicio << ".." << num_fin
         << "], pivote = " << num_pivote << ", i = " << i << endl;
    for (int j = num_inicio; j < num_fin; j++) {
        cout << "   j = " << j << " : " << lista_d[j] << " <= " << num_pivote << "? ";
        if (lista_d[j] <= num_pivote) {
            i++;
            intercambiar(lista_d[i], lista_d[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }
    int num_p = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << num_p
         << ", intercambio datos[" << num_p << "] <-> datos[" << num_fin << "]" << endl;
    cout << "   " << lista_d[num_p] << " <-> " << lista_d[num_fin] << endl;
    intercambiar(lista_d[num_p], lista_d[num_fin]);
    cout << "   Resultado: "; mostrar(lista_d); cout << endl;
    return num_p;
}

void quickSort(vector<int> &lista_d, int num_inicio, int num_fin) {
    if (num_inicio < num_fin) {
        int num_p = particion(lista_d, num_inicio, num_fin);
        quickSort(lista_d, num_inicio, num_p - 1);
        quickSort(lista_d, num_p + 1, num_fin);
    }
}

void quick(vector<int> lista_d) {
    cout << "\n=== ORDENAMIENTO RAPIDO (QUICK SORT) ===\n";
    cout << "Arreglo inicial: "; mostrar(lista_d); cout << endl;
    num_contador_particion = 0;
    quickSort(lista_d, 0, lista_d.size() - 1);
    cout << "\nArreglo ordenado: "; mostrar(lista_d); cout << endl;
}

// ---------- Menu ----------
int main() {
    vector<int> lista_datos = ingresarDatos();
    int num_op;
    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "Datos actuales: "; mostrar(lista_datos); cout << endl;
        cout << "1. Ordenamiento por seleccion\n";
        cout << "2. Ordenamiento burbuja\n";
        cout << "3. Ordenamiento por insercion\n";
        cout << "4. Ordenamiento por insercion con incremento\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "6. Ingresar nuevos valores\n";
        cout << "0. Salir\n";
        cout << "Elija una opcion: ";
        cin >> num_op;
        switch (num_op) {
            case 1: seleccion(lista_datos); break;
            case 2: burbuja(lista_datos); break;
            case 3: insercion(lista_datos); break;
            case 4: insercionIncremento(lista_datos); break;
            case 5: quick(lista_datos); break;
            case 6: lista_datos = ingresarDatos(); break;
            case 0: cout << "Fin del programa." << endl; break;
            default: cout << "Opcion no valida." << endl;
        }
    } while (num_op != 0);
    return 0;
}