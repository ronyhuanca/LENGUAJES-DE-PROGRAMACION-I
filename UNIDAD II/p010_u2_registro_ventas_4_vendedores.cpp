#include <iostream>
using namespace std;

int main() {
    double lista_ventas[4][7], lista_total_vendedor[4]={0,0,0,0}, lista_total_dia[7]={0,0,0,0,0,0,0};
    double real_total_semana=0;
    int i, j;

    cout.setf(ios::fixed);
    cout.precision(2);

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            do {
            	cout << "REGISTRO DE VENTAS DE 4 VENDEDORES DURANTE LOS 7 DIAS DE LA SEMANA" << endl;
                cout << "Venta del vendedor " << i + 1 << " en el dia "<< j + 1 << ": S/ ";
                cin>>lista_ventas[i][j];
                if(lista_ventas[i][j]<0)
                    cout<<"Error: El monto no puede ser negativo.\n";
            } while(lista_ventas[i][j]<0);
        }
        cout<<"\n";
    }

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            lista_total_vendedor[i]+=lista_ventas[i][j];
            lista_total_dia[j]+=lista_ventas[i][j];
            real_total_semana=real_total_semana+lista_ventas[i][j];
        }
    }

    cout<<" MATRIZ DE VENTAS (S/) \n";
    cout<<"\tD1\tD2\tD3\tD4\tD5\tD6\tD7\n";
    for(i=0;i<4;i++) {
        cout<<"V"<<i+1<<"\t";
        for(j=0;j<7;j++)
            cout<<lista_ventas[i][j]<<"\t";
        cout<<"\n";
    }

    cout<<"\n TOTAL POR VENDEDOR \n";
    for(i=0;i<4;i++)
        cout<<"Vendedor "<<i+1<<":\tS/ "<<lista_total_vendedor[i]<<"\n";

    cout<<"\n TOTAL POR DIA \n";
    for(j=0;j<7;j++)
        cout<<"Dia "<<j+1<<":\tS/ "<<lista_total_dia[j]<<"\n";

    cout<<"\nTotal acumulado de la semana:\tS/ "<<real_total_semana<<"\n";

    return 0;
}
