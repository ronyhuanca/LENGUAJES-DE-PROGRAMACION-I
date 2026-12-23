#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    char lista_saludo[5]={'H','o','l','a','\0'};
    char lista_saludo2[]="Hola";
    cout << lista_saludo << endl;
    cout << lista_saludo2<< endl;
    cout << "Tamanio en memoria" << sizeof(lista_saludo2) << endl;

    for(int i=0; lista_saludo2[i]!='\0'; i++)
        cout << "Casilla " << i << " : " << lista_saludo2[i]<<endl;

    return 0;
}