#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int fijo_n = 7;
string lista_dias[fijo_n] = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};

void mostrar(string cad_titulo, int lista_a[]){
	cout << cad_titulo;
	for(int i = 0; i < fijo_n; i++){
		cout << lista_a[i] << " ";
	}
	cout << endl;
}

void copiar(int lista_origen[], int lista_destino[]){
	for(int i = 0; i < fijo_n; i++){
		lista_destino[i] = lista_origen[i];
	}
}

// Seleccion: mayor a menor
void seleccion(int lista_a[], int &dato_comp, int &dato_interc){
	dato_comp = 0;
	dato_interc = 0;
	for(int i = 0; i < fijo_n - 1; i++){
		int num_pos = i;
		for(int j = i + 1; j < fijo_n; j++){
			dato_comp++;
			if(lista_a[j] > lista_a[num_pos]){
				num_pos = j;
			}
		}
		if(num_pos != i){
			int num_aux = lista_a[i];
			lista_a[i] = lista_a[num_pos];
			lista_a[num_pos] = num_aux;
			dato_interc++;
		}
	}
}

// Insercion: mayor a menor (desplazamientos = movimientos)
void insercion(int lista_a[], int &dato_comp, int &dato_mov){
	dato_comp = 0;
	dato_mov = 0;
	for(int i = 1; i < fijo_n; i++){
		int num_clave = lista_a[i];
		int j = i - 1;
		while(j >= 0){
			dato_comp++;
			if(lista_a[j] < num_clave){
				lista_a[j + 1] = lista_a[j];
				dato_mov++;
				j--;
			}
			else{
				break;
			}
		}
		lista_a[j + 1] = num_clave;
	}
}

// Busqueda secuencial del gasto maximo en la lista original
int buscarMayor(int lista_a[], int &dato_comp){
	dato_comp = 0;
	int num_maximo = lista_a[0];
	int num_pos = 0;
	for(int i = 1; i < fijo_n; i++){
		dato_comp++;
		if(lista_a[i] > num_maximo){
			num_maximo = lista_a[i];
			num_pos = i;
		}
	}
	return num_pos;
}

void probar(string cad_nombre, int lista_base[]){
	int lista_a[fijo_n], lista_b[fijo_n];
	int num_cs, num_is, num_ci, num_mi;
	copiar(lista_base, lista_a);
	copiar(lista_base, lista_b);
	seleccion(lista_a, num_cs, num_is);
	insercion(lista_b, num_ci, num_mi);
	cout << "\n--- " << cad_nombre << " ---" << endl;
	mostrar("Entrada:    ", lista_base);
	mostrar("Seleccion:  ", lista_a);
	cout << "  Comparaciones: " << num_cs << " | Intercambios: " << num_is << endl;
	mostrar("Insercion:  ", lista_b);
	cout << "  Comparaciones: " << num_ci << " | Desplazamientos: " << num_mi << endl;
}

int main(){
	int lista_gastos[fijo_n] = {12, 5, 20, 8, 15, 3, 10};
	int lista_orden[fijo_n];

	// 1. Ordenar con seleccion
	copiar(lista_gastos, lista_orden);
	int num_comp_s, num_int_s;
	seleccion(lista_orden, num_comp_s, num_int_s);
	cout << "=== 1. ORDENAMIENTO POR SELECCION (mayor a menor) ===" << endl;
	mostrar("Original: ", lista_gastos);
	mostrar("Ordenado: ", lista_orden);

	// 2. Total, promedio, dias sobre el promedio
	int num_total = 0;
	for(int i = 0; i < fijo_n; i++){
		num_total += lista_gastos[i];
	}
	double real_promedio = (double)num_total / fijo_n;
	int num_sobre = 0;
	for(int i = 0; i < fijo_n; i++){
		if(lista_gastos[i] > real_promedio){
			num_sobre++;
		}
	}
	cout << "\n=== 2. ESTADISTICAS ===" << endl;
	cout << "Total: S/ " << num_total << endl;
	cout << fixed << setprecision(2);
	cout << "Promedio: S/ " << real_promedio << endl;
	cout << "Dias por encima del promedio: " << num_sobre << endl;

	// 3. Busqueda secuencial
	int num_comp_b;
	int num_pos = buscarMayor(lista_gastos, num_comp_b);
	cout << "\n=== 3. BUSQUEDA SECUENCIAL ===" << endl;
	cout << "Gasto mas alto: S/ " << lista_gastos[num_pos] << " el dia " << lista_dias[num_pos] << " (" << num_comp_b << " comparaciones)" << endl;

	// 4. Seleccion vs insercion
	int lista_b[fijo_n], num_comp_i, num_mov_i;
	copiar(lista_gastos, lista_b);
	insercion(lista_b, num_comp_i, num_mov_i);
	cout << "\n=== 4. SELECCION vs INSERCION (lista original) ===" << endl;
	cout << "Seleccion -> Comparaciones: " << num_comp_s << " | Intercambios: " << num_int_s << endl;
	cout << "Insercion -> Comparaciones: " << num_comp_i << " | Desplazamientos: " << num_mov_i << endl;

	// 5. Escenarios extra
	int lista_ya_ordenado[fijo_n] = {20, 15, 12, 10, 8, 5, 3};
	int lista_invertido[fijo_n] = {3, 5, 8, 10, 12, 15, 20};
	cout << "\n=== 5. ESCENARIOS EXTRA ===";
	probar("Ya ordenado (mayor a menor)", lista_ya_ordenado);
	probar("Invertido (menor a mayor)", lista_invertido);

	return 0;
}