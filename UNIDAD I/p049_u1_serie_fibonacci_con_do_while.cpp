#include <iostream>
using namespace std;

int main() {
    int num_n;
    long long num_a = 0, num_b = 1, num_c;
    int i = 1;

    cout << "Ingrese la cantidad de terminos: ";
    cin >> num_n;

    if (num_n > 0) {
        do {
            if (i == 1) {
                cout << num_a << " ";
            } else if (i == 2) {
                cout << num_b << " ";
            } else {
                num_c = num_a + num_b;
                num_a = num_b;
                num_b = num_c;
                cout << num_c << " ";
            }
            i++;
        } while (i <= num_n);
    } else {
        cout << "Por favor, ingrese un numero mayor a 0." << endl;
    }

    return 0;
}