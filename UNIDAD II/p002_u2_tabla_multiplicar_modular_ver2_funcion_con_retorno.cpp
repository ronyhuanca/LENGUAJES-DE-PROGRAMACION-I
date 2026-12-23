// [CORREGIDO] faltaba el limite del for 'i <= ;' (programa incompleto)
#include <iostream>
using namespace std;

int tabla(int num_n);

int main() {
    int num_n;
    cout << "Ingrese el numero del cual desea ver la tabla: " << endl;
    cin >> num_n;

    int num_total = tabla(num_n);

    return 0;
}

int tabla(int num_n) {
    int i;
    for (int i = 1; i <= 10; i++) { 
        cout << num_n << " * " << i << " = " << num_n * i << endl;
    }
    return 1;
}