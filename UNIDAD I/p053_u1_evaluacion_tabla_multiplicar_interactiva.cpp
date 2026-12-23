#include <iostream>

using namespace std;

int main()
{
    int i = 1, num_n_tabla;
    char letra_respuesta;
    
    cout << "Tablas de multiplicar "<<endl;
    cout << "De que numero desea la tabla de multiplicar "<<endl;
    cin >> num_n_tabla;
    do {
         cout << "Tabla del " << num_n_tabla << endl;
        
        for (int i = 1; i <= 10; i++) {
            cout << num_n_tabla << " x " << i << " = " << (num_n_tabla * i) << endl;
        }
        
        cout << "Desea imprimir el siguiente numero? (s/n): "<<endl;
        cin >> letra_respuesta;
        
        	num_n_tabla += 1;
		
		} while (letra_respuesta == 'S' || letra_respuesta == 's');
		
		return 0;
		
}