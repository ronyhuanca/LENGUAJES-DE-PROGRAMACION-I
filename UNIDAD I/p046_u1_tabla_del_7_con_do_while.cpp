#include <iostream>
using namespace std;

int main()
{
    int i = 1,num_n= 10;
    
    cout << "TABLA DEL 7"<< endl;
    
    do{
        cout<<"7 x "<<i<< " = "<<i*7<<endl;
        i=i+1;
    }while(i<=num_n);
	
    return 0;
}
