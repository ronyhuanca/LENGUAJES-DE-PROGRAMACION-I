#include <iostream>
#include <iomanip>
using namespace std;

// ORDENAMIENTO BURBUJA CON BANDERA
void burbuja(string lista_p[], int lista_precio[], int lista_u[],
             int lista_ing[], int num_n, int &dato_comp,
             int &dato_inter, int &dato_pasadas) {

    dato_comp=0;
    dato_inter=0;
    dato_pasadas=0;
    bool es_bandera=true;

    while(es_bandera && dato_pasadas<num_n-1) {
        es_bandera=false;
        dato_pasadas++;

        for(int j=0; j<num_n-dato_pasadas; j++) {
            dato_comp++;

            if(lista_ing[j]<lista_ing[j+1] ||
              (lista_ing[j]==lista_ing[j+1] && lista_u[j]<lista_u[j+1])) {

                int num_aux=lista_ing[j];
                lista_ing[j]=lista_ing[j+1];
                lista_ing[j+1]=num_aux;

                num_aux=lista_precio[j];
                lista_precio[j]=lista_precio[j+1];
                lista_precio[j+1]=num_aux;

                num_aux=lista_u[j];
                lista_u[j]=lista_u[j+1];
                lista_u[j+1]=num_aux;

                string cad_temp=lista_p[j];
                lista_p[j]=lista_p[j+1];
                lista_p[j+1]=cad_temp;

                dato_inter++;
                es_bandera=true;
            }
        }
    }
}

// MOSTRAR TABLA
void mostrar(string lista_p[], int lista_precio[], int lista_u[],
             int lista_ing[], int num_n) {

    cout << "\n";
    cout << left << setw(22) << "PLATO"
         << setw(12) << "PRECIO"
         << setw(12) << "UNIDADES"
         << "INGRESO\n";

    cout << "--------------------------------------------------\n";

    for(int i=0; i<num_n; i++) {
        cout << left << setw(22) << lista_p[i]
             << setw(12) << lista_precio[i]
             << setw(12) << lista_u[i]
             << lista_ing[i] << endl;
    }
}

// PROCESAR ESCENARIOS
void escenario(string cad_nombre, string lista_p[],
               int lista_precio[], int lista_u[], int lista_ing[], int num_n) {

    int num_c, num_in, num_pa;

    cout << "\n========================================";
    cout << "\n" << cad_nombre;
    cout << "\n========================================";

    burbuja(lista_p,lista_precio,lista_u,lista_ing,num_n,num_c,num_in,num_pa);

    mostrar(lista_p,lista_precio,lista_u,lista_ing,num_n);

    cout << "\nComparaciones: " << num_c;
    cout << "\nIntercambios: " << num_in;
    cout << "\nPasadas: " << num_pa << endl;
}

int main() {
    const int fijo_n=8;

    string lista_platos[8]={
        "Aji de gallina","Chairo","Trucha frita",
        "Lomo saltado","Sopa de quinua",
        "Pollo broaster","Cuy chactado",
        "Tallarin saltado"
    };

    int lista_precio[8]={8,5,12,10,4,9,25,7};
    int lista_unidades[8]={45,60,25,50,70,40,8,30};
    int lista_ingreso[8];

    int num_total=0, num_total_u=0, num_mayores=0;
    int num_mayor=0, num_pos=0;

    cout << "\n========================================";
    cout << "\n       MENU DEL COMEDOR UNIVERSITARIO";
    cout << "\n========================================";

    // CALCULAR INGRESOS
    for(int i=0; i<fijo_n; i++) {
        lista_ingreso[i]=lista_precio[i]*lista_unidades[i];
        num_total+=lista_ingreso[i];
        num_total_u+=lista_unidades[i];

        if(lista_unidades[i]>lista_unidades[num_mayor])
            num_mayor=i;
    }

    cout << "\n\nVENTAS DE LA SEMANA";
    mostrar(lista_platos,lista_precio,lista_unidades,lista_ingreso,fijo_n);

    // ESTADISTICAS
    float real_promedio=(float)num_total/fijo_n;

    for(int i=0; i<fijo_n; i++)
        if(lista_ingreso[i]>real_promedio)
            num_mayores++;

    cout << "\n========================================";
    cout << "\n             ESTADISTICAS";
    cout << "\n========================================";

    cout << "\nIngreso total: S/ " << num_total;
    cout << "\nPromedio: S/ " << fixed << setprecision(2) << real_promedio;
    cout << "\nPlatos sobre el promedio: " << num_mayores;
    cout << "\nUnidades totales: " << num_total_u;
    cout << "\nPlato mas vendido: " << lista_platos[num_mayor];
    cout << "\nUnidades vendidas: " << lista_unidades[num_mayor];

    // BUSQUEDA SECUENCIAL
    cout << "\n\n========================================";
    cout << "\n          BUSQUEDA SECUENCIAL";
    cout << "\n========================================";

    string cad_buscar="Trucha frita";
    int num_encontrado=-1;

    for(int i=0; i<fijo_n; i++) {
        if(lista_platos[i]==cad_buscar) {
            num_encontrado=i;
            break;
        }
    }

    cout << "\nBuscar: " << cad_buscar;

    if(num_encontrado!=-1)
        cout << "\nEncontrado en orden original: " << num_encontrado+1;
    else
        cout << "\nNo encontrado";

    cad_buscar="Arroz chaufa";
    num_encontrado=-1;

    for(int i=0; i<fijo_n; i++)
        if(lista_platos[i]==cad_buscar) {
            num_encontrado=i;
            break;
        }

    cout << "\nBuscar: " << cad_buscar;

    if(num_encontrado==-1)
        cout << "\nNo encontrado";

    // COPIAS PARA ORDENAR
    string lista_p[8];
    int lista_pr[8], lista_u[8], lista_ing[8];

    for(int i=0; i<fijo_n; i++) {
        lista_p[i]=lista_platos[i];
        lista_pr[i]=lista_precio[i];
        lista_u[i]=lista_unidades[i];
        lista_ing[i]=lista_precio[i]*lista_unidades[i];
    }

    int num_c,num_in,num_pa;

    burbuja(lista_p,lista_pr,lista_u,lista_ing,fijo_n,num_c,num_in,num_pa);

    cout << "\n\n========================================";
    cout << "\n          RANKING DE INGRESOS";
    cout << "\n========================================";

    mostrar(lista_p,lista_pr,lista_u,lista_ing,fijo_n);

    cout << "\nComparaciones: " << num_c;
    cout << "\nIntercambios: " << num_in;
    cout << "\nPasadas: " << num_pa;

    // PRIMER INGRESO MENOR A 250
    cout << "\n\nPRIMER PLATO CON INGRESO MENOR A S/ 250";

    for(int i=0; i<fijo_n; i++) {
        if(lista_ing[i]<250) {
            cout << "\nPlato: " << lista_p[i];
            cout << "\nPuesto: " << i+1;
            cout << "\nIngreso: S/ " << lista_ing[i];
            break;
        }
    }

    // MEJOR CASO
    string lista_pm[8];
    int lista_prm[8], lista_um[8], lista_im[8];

    for(int i=0; i<fijo_n; i++) {
        lista_pm[i]=lista_p[i];
        lista_prm[i]=lista_pr[i];
        lista_um[i]=lista_u[i];
        lista_im[i]=lista_ing[i];
    }

    escenario("MEJOR CASO: YA ORDENADO",
              lista_pm,lista_prm,lista_um,lista_im,fijo_n);

    // PEOR CASO: INVERTIDO
    string lista_pi[8];
    int lista_pri[8], lista_ui[8], lista_ii[8];

    for(int i=0; i<fijo_n; i++) {
        int j=fijo_n-1-i;
        lista_pi[i]=lista_p[j];
        lista_pri[i]=lista_pr[j];
        lista_ui[i]=lista_u[j];
        lista_ii[i]=lista_ing[j];
    }

    escenario("PEOR CASO: INVERTIDO",
              lista_pi,lista_pri,lista_ui,lista_ii,fijo_n);

    cout << "\n========================================";
    cout << "\n             FIN DEL PROGRAMA";
    cout << "\n========================================\n";

    return 0;
}