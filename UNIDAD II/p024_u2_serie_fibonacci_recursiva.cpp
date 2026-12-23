#include<iostream>
using namespace std;

int fibo(int num_n) {
    if (num_n <= 1) return num_n;
    return fibo(num_n - 1) + fibo(num_n - 2);
}

void imp(int num_n, int i = 0) {
    if (i > num_n) return;
    cout << fibo(i) << " ";
    imp(num_n, i + 1);
}
 
int main() {
    int num_numero = 10;
    imp(num_numero);
    return 0;
}