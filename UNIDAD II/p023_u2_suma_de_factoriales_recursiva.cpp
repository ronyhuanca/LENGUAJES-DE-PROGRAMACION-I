#include<iostream>
using namespace std;

int factorial(int num_n){
	if (num_n == 0)
		return 1;
	else
		return factorial(num_n-1) * num_n;
}

int suma(int num_n){
	if (num_n == 0)                     
		return 0;
	else
		return factorial(num_n) + suma(num_n-1);   
}

int main ()
{
	int num_n;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> num_n;
	
	cout << "La suma de 1! + ... + " << num_n << "! es : " << suma(num_n) << endl;
	
	return 0;
}