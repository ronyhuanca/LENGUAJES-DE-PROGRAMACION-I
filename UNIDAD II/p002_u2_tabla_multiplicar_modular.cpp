#include <iostream>
using namespace std;

//variable global 
int num_n; 

//prototipo de la funcion 
void mostrarTabla(int);

int main(){
    cout << "Ingrese un numero (1 al 9) ";
    cin >> num_n; 
    cout << "\nTabla de multiplicar del : " << num_n << "\n";
    mostrarTabla(num_n);
    return 0;
}

//funcion que muestra la tabla de multiplicar 
void mostrarTabla(int num_n){
    int i; // Variable Local 
    for (i = 1; i <= 10; i++)   
    {
        cout << num_n << " * " << i << " = " << num_n*i << endl;
    }
}