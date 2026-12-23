#include <iostream>
using namespace std;

int main()
{
    int i = 1, num_suma = 0,num_n= 0, num_num;
    
    cout << "ingrese la cantidad de datos : ";
    cin >> num_n;
    
    do{
        cout<<"Ingrese numero :"<<i<<endl;
        cin >> num_num;
        num_suma = num_suma + num_num;
        i=i+1;
    }while(i<=num_n);
	
	cout<< "Suma total = "<<num_suma<<endl; 
	cout<<"Promedio = "<<num_suma/num_n<<endl;
    return 0;
}

