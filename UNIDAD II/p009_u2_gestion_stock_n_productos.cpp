#include <iostream>
using namespace std;

int main() {
    int num_n, i, num_limite, num_total=0, num_bajo_limite=0;
    int lista_stock[20], num_mayor, num_menor, num_pos_mayor=0, num_pos_menor=0;

    do {
    	cout << "GESTION DEL STOCK DE UN CONJUNTO DE N PRODUCTOS (N ingresado por el usuario, entre 1 y 20)" << endl;
        cout<<"Ingrese la cantidad de productos (1-20): ";
        cin>>num_n;
        if(num_n<1 || num_n>20)
            cout<<"Error: N debe estar entre 1 y 20.\n";
    } while(num_n<1 || num_n>20);

    cout<<"\n";

    for(i=0;i<num_n;i++) {
        do {
            cout<<"Unidades del producto "<<i+1<<": ";
            cin>>lista_stock[i];
            if(lista_stock[i]<0)
                cout<<"Error: las unidades no pueden ser negativas.\n";
        } while(lista_stock[i]<0);
    }

    do {
        cout<<"\nIngrese el limite minimo de stock (L): "; cin >> num_limite;
        if(num_limite<0)
            cout<<"Error: el limite no puede ser negativo.\n";
    } while(num_limite<0);

    num_mayor=lista_stock[0];
    num_menor=lista_stock[0];

    for(i=0;i<num_n;i++) {
        num_total+=lista_stock[i];

        if(lista_stock[i]>num_mayor) {
            num_mayor=lista_stock[i];
            num_pos_mayor=i;
        }

        if(lista_stock[i]<num_menor) {
            num_menor=lista_stock[i];
            num_pos_menor=i;
        }

        if(lista_stock[i]<num_limite)
            num_bajo_limite++;
    }

    cout<<"\n--- REPORTE DE INVENTARIO ---\n";
    cout<<"Total en existencia:\t"<<num_total<<" unidades\n";
    cout<<"Mayor stock:\t\tProducto "<<num_pos_mayor+1<<" (indice "<<num_pos_mayor+1<<") con "<<num_mayor<<" unidades\n";
    cout<<"Menor stock:\t\tProducto "<<num_pos_menor+1<<" (indice "<<num_pos_menor+1<<") con "<<num_menor<<" unidades\n";
    cout<<"Productos bajo L="<<num_limite<<":\t"<<num_bajo_limite<<"\n";

    if(num_bajo_limite>0)
        cout<<"\nALERTA: hay "<<num_bajo_limite<<" producto(s) que requieren reabastecimiento.\n";
    else
        cout<<"\nTodos los productos cumplen con el stock minimo.\n";

    return 0;
}
