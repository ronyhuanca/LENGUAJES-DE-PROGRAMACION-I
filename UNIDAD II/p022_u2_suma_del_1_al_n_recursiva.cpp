// [CORREGIDO] faltaba la llave final '}' del main (programa incompleto)
#include<iostream>
using namespace std;

int suma(int num_n){
	if (num_n == 0)                
		return 0;
	else
		return suma(num_n-1) + num_n;  
}

int main ()
{
	int num_n;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> num_n;
	
	cout << "La suma de 1 a " << num_n << " es : " << suma(num_n) << endl;
	return 0;
}
