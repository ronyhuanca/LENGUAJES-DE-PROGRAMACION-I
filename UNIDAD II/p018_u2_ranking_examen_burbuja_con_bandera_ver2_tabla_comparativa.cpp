//Problema: "El ranking del primer examen"
#include <iostream>
#include <string>
using namespace std;

const int fijo_n=8;
const int fijo_nota_aprobatoria=11;

void bubbleSort(int lista_v[], int num_n, long &dato_comparaciones, long &dato_intercambios, int &dato_pasadas) {
    int i=0;
    bool es_hubo_cambio;

    dato_comparaciones=0;
    dato_intercambios=0;
    dato_pasadas=0;

    do {
        es_hubo_cambio=false;
        dato_pasadas++;

        for(int j=0;j<num_n-1-i;j++) {
            dato_comparaciones++;

            if(lista_v[j]<lista_v[j+1]) {
                int num_aux=lista_v[j];
                lista_v[j]=lista_v[j+1];
                lista_v[j+1]=num_aux;

                dato_intercambios++;
                es_hubo_cambio=true;
            }
        }

        i++;
    } while(es_hubo_cambio && i<num_n-1);
}

void mostrarNotas(int lista_v[], int num_n) {
    for(int i=0;i<num_n;i++)
        cout<<lista_v[i]<<" ";

    cout<<"\n";
}

void mostrarRanking(int lista_v[], int num_n) {
    cout<<"Puesto\tNota\tEstado\n";
    cout<<"------\t----\t------\n";

    for(int i=0;i<num_n;i++) {
        cout<<i+1<<"\t"<<lista_v[i]<<"\t";

        if(lista_v[i]>=fijo_nota_aprobatoria)
            cout<<"Aprobado";
        else
            cout<<"Desaprobado";

        cout<<"\n";
    }
}

void analizar(string cad_titulo, int lista_original[], int num_n, long &dato_comparaciones, long &dato_intercambios, int &dato_pasadas) {
    int lista_v[fijo_n];
    int num_aprobados=0;
    double real_suma=0;

    for(int i=0;i<num_n;i++)
        lista_v[i]=lista_original[i];

    cout<<cad_titulo<<"\n";

    cout<<"Notas antes de ordenar: ";
    mostrarNotas(lista_v,num_n);
    cout<<"\n";

    bubbleSort(lista_v,num_n,dato_comparaciones,dato_intercambios,dato_pasadas);

    cout<<"RANKING (mayor a menor)\n";
    mostrarRanking(lista_v,num_n);
    cout<<"\n";

    for(int i=0;i<num_n;i++) {
        real_suma=real_suma+lista_v[i];

        if(lista_v[i]>=fijo_nota_aprobatoria)
            num_aprobados++;
    }

    cout<<"Promedio del grupo: "<<real_suma/num_n<<"\n";
    cout<<"Aprobaron: "<<num_aprobados<<" de "<<num_n<<"\n";
    cout<<"Desaprobaron: "<<num_n-num_aprobados<<"\n";
    cout<<"\n";

    cout<<"Comparaciones\tIntercambios\tPasadas\n";
    cout<<dato_comparaciones<<"\t\t"<<dato_intercambios<<"\t\t"<<dato_pasadas<<"\n";
    cout<<"\n";
}

int main() {
    int lista_notas[fijo_n]={12,17,9,15,20,11,14,8};
    int lista_mejor[fijo_n]={20,17,15,14,12,11,9,8};
    int lista_peor[fijo_n]={8,9,11,12,14,15,17,20};

    long lista_comp[3];
    long lista_inter[3];
    int lista_pas[3];

    analizar("ESCENARIO 1: Notas reales del grupo",lista_notas,fijo_n,lista_comp[0],lista_inter[0],lista_pas[0]);
    analizar("ESCENARIO 2: Mejor caso (ya ordenadas)",lista_mejor,fijo_n,lista_comp[1],lista_inter[1],lista_pas[1]);
    analizar("ESCENARIO 3: Peor caso (al reves)",lista_peor,fijo_n,lista_comp[2],lista_inter[2],lista_pas[2]);

    cout<<"TABLA COMPARATIVA\n";
    cout<<"Caso\tComp.\tInterc.\tPasadas\n";
    cout<<"Real\t"<<lista_comp[0]<<"\t"<<lista_inter[0]<<"\t"<<lista_pas[0]<<"\n";
    cout<<"Mejor\t"<<lista_comp[1]<<"\t"<<lista_inter[1]<<"\t"<<lista_pas[1]<<"\n";
    cout<<"Peor\t"<<lista_comp[2]<<"\t"<<lista_inter[2]<<"\t"<<lista_pas[2]<<"\n";

    return 0;
}