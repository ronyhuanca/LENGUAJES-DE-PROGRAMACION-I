#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

void mostrar(vector<int> lista_a) {
    cout << "[ ";
    for (int num_x : lista_a) cout << num_x << " ";
    cout << "]\n";
}

void seleccion(vector<int>& lista_a) {
    int num_n = lista_a.size();

    for (int i = 0; i < num_n - 1; i++) {
        int num_m = i;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = i + 1; j < num_n; j++) {
            cout << lista_a[j] << " < " << lista_a[num_m] << "? ";
            if (lista_a[j] < lista_a[num_m]) {
                num_m = j;
                cout << "Si, nuevo menor\n";
            } else cout << "No\n";
        }

        if (num_m != i) {
            cout << "Intercambio datos[" << i << "] con datos[" << num_m << "]\n";
            swap(lista_a[i], lista_a[num_m]);
        }

        mostrar(lista_a);
    }
}

void burbuja(vector<int>& lista_a) {
    int num_n = lista_a.size();

    for (int i = 0; i < num_n - 1; i++) {
        bool es_cambio = false;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = 0; j < num_n - 1 - i; j++) {
            cout << lista_a[j] << " > " << lista_a[j + 1] << "? ";

            if (lista_a[j] > lista_a[j + 1]) {
                swap(lista_a[j], lista_a[j + 1]);
                es_cambio = true;
                cout << "Si, intercambio\n";
            } else cout << "No\n";

            mostrar(lista_a);
        }

        if (!es_cambio) break;
    }
}

void insercion(vector<int>& lista_a) {
    for (int i = 1; i < (int)lista_a.size(); i++) {
        int num_temp = lista_a[i], j = i;

        cout << "\nPasada " << i << " (temp = " << num_temp << ")\n";

        while (j > 0 && lista_a[j - 1] > num_temp) {
            cout << lista_a[j - 1] << " > " << num_temp << ", desplaza\n";
            lista_a[j] = lista_a[j - 1];
            j--;
            mostrar(lista_a);
        }

        lista_a[j] = num_temp;
        cout << "Inserta en posicion " << j << ": ";
        mostrar(lista_a);
    }
}

void shell(vector<int>& lista_a) {
    int num_n = lista_a.size();

    for (int num_gap = num_n / 2; num_gap > 0; num_gap /= 2) {
        cout << "\nIncremento = " << num_gap << endl;

        for (int i = num_gap; i < num_n; i++) {
            int num_temp = lista_a[i], j = i;

            cout << "\ni = " << i << " (temp = " << num_temp << ")\n";

            while (j >= num_gap && lista_a[j - num_gap] > num_temp) {
                cout << lista_a[j - num_gap] << " > " << num_temp << ", desplaza\n";
                lista_a[j] = lista_a[j - num_gap];
                j -= num_gap;
                mostrar(lista_a);
            }

            lista_a[j] = num_temp;
            cout << "Inserta en posicion " << j << ": ";
            mostrar(lista_a);
        }
    }
}

int particion(vector<int>& lista_a, int num_inicio, int num_fin) {
    int num_pivote = lista_a[num_fin], i = num_inicio - 1;

    cout << "\nTramo [" << num_inicio << ".." << num_fin
         << "], pivote = " << num_pivote << ", i = " << i << endl;

    for (int j = num_inicio; j < num_fin; j++) {
        cout << "j = " << j << ": " << lista_a[j]
             << " <= " << num_pivote << "? ";

        if (lista_a[j] <= num_pivote) {
            i++;
            if (i != j) {
                swap(lista_a[i], lista_a[j]);
                cout << "Si, intercambio\n";
            } else cout << "Si, sin intercambio\n";
        } else cout << "No\n";

        mostrar(lista_a);
    }

    int num_p = i + 1;
    cout << "P = i + 1 = " << num_p << endl;

    swap(lista_a[num_p], lista_a[num_fin]);

    cout << "Pivote en posicion definitiva: ";
    mostrar(lista_a);

    return num_p;
}

void quickSort(vector<int>& lista_a, int num_inicio, int num_fin) {
    if (num_inicio < num_fin) {
        int num_p = particion(lista_a, num_inicio, num_fin);
        quickSort(lista_a, num_inicio, num_p - 1);
        quickSort(lista_a, num_p + 1, num_fin);
    }
}

int main() {
    int num_op, num_n;

    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "1. Por seleccion\n";
        cout << "2. Burbuja\n";
        cout << "3. Por insercion\n";
        cout << "4. Por insercion con incremento (Shell)\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "0. Salir\n";
        cout << "==========================================\n";
        cout << "Elija el metodo: ";
        cin >> num_op;

        if (num_op == 0) {
            cout << "\nPrograma finalizado.\n";
            break;
        }

        if (num_op < 1 || num_op > 5) {
            cout << "\nOpcion incorrecta.\n";
            continue;
        }

        cout << "\nIngrese la cantidad de elementos: ";
        cin >> num_n;

        if (num_n <= 0) {
            cout << "Cantidad no valida.\n";
            continue;
        }

        vector<int> lista_a(num_n);

        cout << "\nIngrese los datos del arreglo:\n";

        for (int i = 0; i < num_n; i++) {
            cout << "datos[" << i << "] = ";
            cin >> lista_a[i];
        }

        cout << "\nArreglo inicial: ";
        mostrar(lista_a);

        cout << "\nPRUEBA DE ESCRITORIO\n";

        switch (num_op) {
            case 1: seleccion(lista_a); break;
            case 2: burbuja(lista_a); break;
            case 3: insercion(lista_a); break;
            case 4: shell(lista_a); break;
            case 5: quickSort(lista_a, 0, num_n - 1); break;
        }

        cout << "\n========== RESULTADO FINAL ==========\n";
        mostrar(lista_a);

    } while (true);

    return 0;
}
