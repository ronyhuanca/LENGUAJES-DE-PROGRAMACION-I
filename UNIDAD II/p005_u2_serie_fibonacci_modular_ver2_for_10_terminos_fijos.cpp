#include <iostream>
using namespace std;

int calcularF(int num_n);

int main()
{
    cout << "SERIE FIBONACCI" << endl;
	calcularF(10);
    cout << "La serie Fibonacci de los primeros 10 numeros es: " << endl;
    
    return 0;
}

int calcularF(int num_n)
{
    int num_a = 0, num_b = 1, num_c;
    for (int i = 1; i <= num_n; i++){
        cout << num_a << " ";
        num_c = num_a + num_b;
        num_a = num_b;
        num_b = num_c;
    }
    return 0;
}