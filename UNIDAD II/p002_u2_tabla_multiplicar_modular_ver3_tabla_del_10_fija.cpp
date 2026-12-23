#include <iostream>
using namespace std;

int calcularTabla(int num_n);

int main()
{
    cout << "TABLA DE MULTIPLICAR DEL 10" << endl;
    calcularTabla(10);
    return 0;
}

int calcularTabla(int num_n)
{
    for (int i = 1; i <= 10; i++)
    {
        cout << num_n << " x " << i << " = " << num_n * i << endl;
    }
    return 0;
}