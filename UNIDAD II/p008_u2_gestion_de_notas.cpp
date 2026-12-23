#include <iostream>
using namespace std;

int main() {
    int num_n, i, num_aprobados=0, num_desaprobados=0;
    double lista_notas[30], real_suma=0, real_promedio, real_mayor, real_menor;

    cout.setf(ios::fixed);
    cout.precision(2);

    do {
    	cout << "GESTIONN DE NOTAS " << endl;
        cout << "\nIngrese la cantidad de estudiantes (1-30): "; cin >> num_n;
        if(num_n<1 || num_n>30)
            cout << "Error: N debe estar entre 1 y 30.\n";
    } while(num_n<1 || num_n>30);

    cout<<"\n";

    for(i=0;i<num_n;i++) {
        do {
            cout<<"Nota del estudiante "<<i+1<<": ";
            cin>>lista_notas[i];
            if(lista_notas[i]<0 || lista_notas[i]>20)
                cout<<"Error: la nota debe estar entre 0 y 20.\n";
        } while(lista_notas[i]<0 || lista_notas[i]>20);
    }

    real_mayor=lista_notas[0];
    real_menor=lista_notas[0];

    for(i=0;i<num_n;i++) {
        real_suma+=lista_notas[i];

        if(lista_notas[i]>real_mayor)
            real_mayor=lista_notas[i];

        if(lista_notas[i]<real_menor)
            real_menor=lista_notas[i];

        if(lista_notas[i]>=10.5)
            num_aprobados++;
        else
            num_desaprobados++;
    }

    real_promedio=real_suma/num_n;

    cout<<"\n RESULTADOS \n";
    cout<<"Promedio general:\t"<<real_promedio<<"\n";
    cout<<"Nota mas alta:\t\t"<<real_mayor<<"\n";
    cout<<"Nota mas baja:\t\t"<<real_menor<<"\n";
    cout<<"Aprobados:\t\t"<<num_aprobados<<"\n";
    cout<<"Desaprobados:\t\t"<<num_desaprobados<<"\n";

    return 0;
}
