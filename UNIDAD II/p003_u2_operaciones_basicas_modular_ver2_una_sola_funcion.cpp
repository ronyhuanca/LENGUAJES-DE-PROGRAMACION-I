#include <iostream>
using namespace std;

int num_a, num_b;

void calcular(int, int);

int main() {
    cout << "ingrese a: ";
    cin >> num_a;
    cout << "ingrese b: ";
    cin >> num_b;
    
    calcular(num_a, num_b);
    
    return 0;
}

void calcular(int num_a, int num_b){
    cout << "Suma: " << num_a + num_b << endl;
    cout << "Resta: " << num_a - num_b << endl;
    cout << "Multiplicacion: " << num_a * num_b << endl;
    cout << "Division: " << num_a / num_b << endl;
}