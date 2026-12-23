#include <iostream>

using namespace std;

int main()
{
    int i = 1;
    char letra_respuesta;

    do {
        cout << "Numero: " << i << endl;
        i=i+1;
        cout << "Desea imprimir el siguiente numero? (s/n): ";
        cin >> letra_respuesta;
		} while (letra_respuesta == 'S' || letra_respuesta == 's');
		
		return 0;
		
}