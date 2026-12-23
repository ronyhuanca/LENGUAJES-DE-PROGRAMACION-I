#include <iostream>
using namespace std;

// Variables globales
int num_a, num_b;

// Prototipos de funciones
void sumar(int, int);
void restar(int, int);
void multiplicar(int, int);
void dividir(int, int);

int main(){
    cout << "Ingrese el numero a : ";
    cin >> num_a;
    
    cout << "Ingrese el numero b : ";
    cin >> num_b;

    sumar(num_a, num_b);
    restar(num_a, num_b);
    multiplicar(num_a, num_b);
    dividir(num_a, num_b);

    return 0;
}

void sumar(int num_a, int num_b){
    cout << "Suma: " << num_a + num_b << endl;
}

void restar(int num_a, int num_b){
    cout << "Resta: " << num_a - num_b << endl;
}

void multiplicar(int num_a, int num_b){
    cout << "Multiplicacion: " << num_a * num_b << endl;
}

void dividir(int num_a, int num_b){
    if (num_b == 0)
        cout << "Division:       Error: no se puede dividir entre cero." << endl;
    else
        cout << "Division:       " << (float)num_a / num_b << endl;
}