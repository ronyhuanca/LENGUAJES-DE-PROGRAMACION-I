#include <iostream>

using namespace std;
	int fibo(int num_n) {
    	if (num_n == 0)
    		return 0;
		else if (num_n <= 1) 
        	return num_n;
        else
    		return fibo(num_n - 1) + fibo(num_n - 2);
}
int main() {
    int num_n;

    cout << "Ingresa un numero: ";
    cin >> num_n;
    for (int i = 0; i <= num_n; i++) {
        cout << fibo(i);
        if (i < num_n) 
            cout << ", ";
    }

}