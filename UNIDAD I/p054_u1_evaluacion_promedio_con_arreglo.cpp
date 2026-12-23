// [CORREGIDO] sobraba un '-' al final de la declaracion (no compilaba)
#include <iostream>

using namespace std;

int main()
{
    int num_n = 0, i;
    double real_suma = 0, real_nota;
    
    cout << "Ingrese la cantidad de notas: "<<endl;
    cin >> num_n;
    
    double lista_notas[num_n];
    
    for (i = 0; i < num_n; i++) {
        cout << "Ingrese la nota " << i + 1 << ": "<<endl;
        cin >> real_nota;
        lista_notas[i] = real_nota;
        real_suma = real_suma + real_nota;
    }
    
    
    cout << "LA LISTA DE TODAS LAS NOTAS"<<endl;
    for (i = 0; i < num_n; i++) {
        cout << "Nota en indice [" << i << "]: " << lista_notas[i] << endl;
    }
    
    cout << "El promedio de notas es: " << real_suma / num_n << endl;
    
    return 0;
}