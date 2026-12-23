// [CORREGIDO] linea 'nota <=5 10.4' invalida y cadena if/else mal encadenada (no compilaba)
#include <iostream>
using namespace std;

int main()
{
    double real_nota,real_n,i=0;
    
    cout<<"Ingrese la cantidad de notas"<<endl;
    cin >> real_n;
    
    do {
        cout << "Ingrese la nota del Examen Parcial (0 a 20) "<<i<<" : "<<endl;
        cin >> real_nota;

        if (real_nota < 0 || real_nota > 20) {
            cout <<endl<< "La nota ingresada no es correcta " << endl;
        }
        else if (real_nota >= 10.5 && real_nota <= 20) {
        cout << "Estado: Aprobado" << endl;
    	} 
    	else if (real_nota >= 0 && real_nota <= 10.4) {
        cout << "Estado: Desprobado" << endl;
    	}
		else {
        cout << "nota no valida" << endl;
   		}
   		 i = i + 1;
    } while (i<=real_n);


    return 0;
}
