#include <iostream>
using namespace std;

int main()
{
    double real_monto, real_saldo_total=0;
    char letra_res;
    
    do{
    	cout << "ingrese el monto que desea ingresar (S/.1, S/.2, S/.5, S/.10, S/.20) : S/.";
    	cin >> real_monto;
    
    	if (real_monto != 1 && real_monto != 2 && real_monto != 5 && real_monto != 10 && real_monto != 20){
    	cout << "El valor ingresado no es correcto"<<endl;
    	break;
		}
        real_saldo_total = real_saldo_total + real_monto;
        cout << "Saldo actual : S/."<<real_saldo_total<<endl;
        
        cout << "Desea ingresar mas dinero? (S = si, N = no): "<<endl;
        cin >> letra_res;
    }while(letra_res == 'S' || letra_res == 's');
	
	cout<< "Saldo total = "<<real_saldo_total<<endl; 
    return 0;
}
