#include <iostream>
using namespace std;

int main()
{
    int num_suma = 0,num_n= 0;
    
    do{
        cout<<"Numero :"<<num_n<<endl;
        cin >> num_n;
        num_suma = num_suma + num_n;
        num_n = num_n + 1;
    } while(num_n <= 10);

    return 0;
}

//suma parcial