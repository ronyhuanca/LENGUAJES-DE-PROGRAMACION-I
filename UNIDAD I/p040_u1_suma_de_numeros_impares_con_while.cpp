#include <iostream>
using namespace std;

int main() {
    int num_contador = 1;
    int num_suma = 0; 

    while(num_contador <= 10) {
        cout << "Numero: " << num_contador << endl;
        if (num_contador%2 != 0)
		num_suma = num_suma + num_contador; 
        num_contador = num_contador + 1;
    }

    cout << "La suma total  de los numeros pares es: " << num_suma << endl;

    return 0;
}