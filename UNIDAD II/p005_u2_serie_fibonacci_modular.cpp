#include <iostream>
using namespace std;
void Fibonacci(int num_n);

int main() {
    int num_n;

    cout << "Ingrese la cantidad de terminos: ";
    cin >> num_n;

    if (num_n > 0) {
        Fibonacci(num_n);
    } else {
        cout << "Por favor, ingrese un numero mayor a 0." << endl;
    }

    return 0;
}

void Fibonacci(int num_n) {
    int num_a = 0, num_b = 1, num_c;
    int i = 1;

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

    cout << endl;
}