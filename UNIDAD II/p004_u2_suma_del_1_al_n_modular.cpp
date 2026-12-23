#include <iostream>
using namespace std;

int calcularSuma(int num_n);

int main() {
    int num_total = calcularSuma(10);
    cout << "La suma total del 1 al 10 es : " << num_total << endl;

    return 0;
}

int calcularSuma(int num_n) {
    int num_suma = 0, i;
    for (int i = 1; i <= num_n; i++){
    	cout << i <<endl;
        num_suma += i;
	}
    return num_suma;
}