#include<iostream>
using namespace std;

int factorial(int num_n){    
	if (num_n == 0)
		return 1;
	else
		return factorial(num_n-1)*num_n;
}

int main ()
{
	int num_n;
	
	cout << "Ingrese un numero entero y positivo n: " << endl;   
	cin >> num_n;
	
	cout << "El factorial de " << num_n << " es : " << factorial(num_n) << endl;  
	return 0;                  
}
