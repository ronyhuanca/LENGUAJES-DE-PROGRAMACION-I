#include <iostream>
using namespace std;

int main() {
    double real_suma = 0,real_alto_c=0;
    double real_consumo=0;

    cout << "CONSUMO DE kWh UN HOGAR DURANTE 7 DIAS" << endl;

    for (int i = 1; i <= 7; i++) {
    	cout << "Ingrese el consumo en kWh dia " << i << ": "<<endl;
    	cin >> real_consumo;
        real_suma = real_suma + real_consumo;
        
        if (real_consumo > 15) {
            real_alto_c += 1;
        }
    }
    
    double real_prom = real_suma / 7
	;

    cout << "Consumo acumulado total de la semana: " << real_suma << endl;
	cout << "El promedio diario: " << real_prom << endl;
	cout << "Cantidad de dias con exceso de consumo: " << real_alto_c << endl;

    return 0;
}