// Programa: Promedio de Notas con bucle for
// Funcion : Solicita la cantidad de notas a promediar, lee cada nota con un bucle for y calcula el promedio dividiendo la suma entre el numero de notas.
#include <iostream>
using namespace std;

int main() {
    int num_suma = 0,num_nota=0,num_n;

    cout << "PROMEDIO DE NOTAS" << endl;
    cout << "Leer n notas" << endl;
    cin >> num_n;

    for (int i = 1; i <= num_n; i++) {
    	cout << "Ingrese la nota " << i << ": "<<endl;
    	cin >> num_nota;
        num_suma = num_suma + num_nota;
    }

    cout << "La suma de notas es: " << num_suma << endl;
	cout << "El promedio de notas es: " << num_suma/num_n << endl;

    return 0;
}