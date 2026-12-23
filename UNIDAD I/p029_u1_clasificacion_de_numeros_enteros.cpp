// [CORREGIDO] 'P LO' debia ser 'PAR' (no compilaba)
// Programa: Clasificacion de Numeros Enteros
// Funcion : Solicita 10 numeros enteros, calcula su suma y cuenta cuantos son pares, impares y nulos usando un bucle for con acumulador y contadores multiples.
#include <iostream>
using namespace std;

int main() {
    double real_suma = 0;
    int fijo_nulo=0, fijo_par=0, fijo_impar=0, num_n=0;

    cout << "NUMEROS PARES E IMPARES" << endl;
    
    for (int i = 1; i <= 10; i++) {
    	cout << "Ingrese el numero " << i << ": "<<endl;
    	cin >> num_n;
        real_suma = real_suma + num_n;
        
        if (num_n == 0) {
            fijo_nulo += 1;
        }
        
        if (num_n%2 == 0) {
            fijo_par += 1;
        }
        
        if (num_n%2 == 1) {
            fijo_impar += 1;
        }
    }
    

    cout << "Suma total de numeros : " << real_suma << endl;         
	cout << "Total de numeros pares : " << fijo_par << endl;
	cout << "Total de numeros impares : " << fijo_impar << endl;
	cout << "Total de numeros nulos : " << fijo_nulo << endl;

    return 0;
}