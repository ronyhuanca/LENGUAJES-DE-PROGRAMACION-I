#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int fijo_n = 8;

struct Plato{
	string cad_nombre;
	double real_precio;
	int num_unidades;
	double real_ingreso;
};

// Datos del enunciado (en el orden de la pizarra)
Plato lista_datos[fijo_n] = {
	{"Aji de gallina", 8, 45, 0},
	{"Chairo", 5, 60, 0},
	{"Trucha frita", 12, 25, 0},
	{"Lomo saltado", 10, 50, 0},
	{"Sopa de quinua", 4, 70, 0},
	{"Pollo broaster", 9, 40, 0},
	{"Cuy chactado", 25, 8, 0},
	{"Tallarin saltado", 7, 30, 0}
};

const double fijo_limite = 250;

void copiar(Plato lista_origen[], Plato lista_destino[]){
	for(int i = 0; i < fijo_n; i++){
		lista_destino[i] = lista_origen[i];
	}
}

void mostrar(string cad_titulo, Plato lista_a[]){
	cout << cad_titulo << endl;
	for(int i = 0; i < fijo_n; i++){
		cout << "  " << (i + 1) << ". " << left << setw(18) << lista_a[i].cad_nombre << right
			<< "S/ " << setw(6) << lista_a[i].real_ingreso << "  (" << lista_a[i].num_unidades << " und)" << endl;
	}
}

// Criterios: 1) mayor ingreso, 2) si empatan, mayor cantidad de unidades
bool debeIntercambiar(Plato dato_x, Plato dato_y){
	if(dato_x.real_ingreso < dato_y.real_ingreso){
		return true;
	}
	if(dato_x.real_ingreso == dato_y.real_ingreso && dato_x.num_unidades < dato_y.num_unidades){
		return true;
	}
	return false;
}

// Burbuja con bandera
void burbuja(Plato lista_a[], int &dato_comp, int &dato_interc, int &dato_pasadas){
	dato_comp = 0;
	dato_interc = 0;
	dato_pasadas = 0;
	bool es_hubo_cambio = true;
	for(int i = 0; i < fijo_n - 1 && es_hubo_cambio; i++){
		es_hubo_cambio = false;
		dato_pasadas++;
		for(int j = 0; j < fijo_n - 1 - i; j++){
			dato_comp++;
			if(debeIntercambiar(lista_a[j], lista_a[j + 1])){
				Plato dato_aux = lista_a[j];
				lista_a[j] = lista_a[j + 1];
				lista_a[j + 1] = dato_aux;
				dato_interc++;
				es_hubo_cambio = true;
			}
		}
	}
}

// Busqueda secuencial por nombre: devuelve puesto (1..N) o -1
int buscarPorNombre(Plato lista_a[], string cad_nombre, int &dato_comp){
	dato_comp = 0;
	for(int i = 0; i < fijo_n; i++){
		dato_comp++;
		if(lista_a[i].cad_nombre == cad_nombre){
			return i + 1;
		}
	}
	return -1;
}

// Primer plato del ranking con ingreso menor al limite
int buscarMenorLimite(Plato lista_a[], int &dato_comp){
	dato_comp = 0;
	for(int i = 0; i < fijo_n; i++){
		dato_comp++;
		if(lista_a[i].real_ingreso < fijo_limite){
			return i + 1;
		}
	}
	return -1;
}

void probar(string cad_nombre, Plato lista_base[]){
	Plato lista_a[fijo_n];
	int num_c, num_s, num_p;
	copiar(lista_base, lista_a);
	burbuja(lista_a, num_c, num_s, num_p);
	cout << "\n--- " << cad_nombre << " ---" << endl;
	cout << "Comparaciones: " << num_c << " | Intercambios: " << num_s << " | Pasadas: " << num_p << endl;
}

int main(){
	// 1. Ingreso de cada plato
	for(int i = 0; i < fijo_n; i++){
		lista_datos[i].real_ingreso = lista_datos[i].real_precio * lista_datos[i].num_unidades;
	}
	cout << fixed << setprecision(2);
	cout << "=== 1. INGRESO DE CADA PLATO ===" << endl;
	for(int i = 0; i < fijo_n; i++){
		cout << left << setw(18) << lista_datos[i].cad_nombre << right << "S/ " << lista_datos[i].real_precio
			<< " x " << lista_datos[i].num_unidades << " = S/ " << lista_datos[i].real_ingreso << endl;
	}

	// 2. Ranking con burbuja con bandera
	Plato lista_ranking[fijo_n];
	int num_comp, num_interc, num_pasadas;
	copiar(lista_datos, lista_ranking);
	burbuja(lista_ranking, num_comp, num_interc, num_pasadas);
	cout << "\n=== 2. RANKING (burbuja con bandera) ===" << endl;
	mostrar("Ranking:", lista_ranking);

	// 3. Totales, promedio, platos sobre el promedio, plato mas vendido
	double real_total = 0;
	int num_unidades_totales = 0;
	for(int i = 0; i < fijo_n; i++){
		real_total += lista_datos[i].real_ingreso;
		num_unidades_totales += lista_datos[i].num_unidades;
	}
	double real_promedio = real_total / fijo_n;
	int num_sobre = 0;
	int num_mas_vendido = 0;
	for(int i = 0; i < fijo_n; i++){
		if(lista_datos[i].real_ingreso > real_promedio){
			num_sobre++;
		}
		if(lista_datos[i].num_unidades > lista_datos[num_mas_vendido].num_unidades){
			num_mas_vendido = i;
		}
	}
	cout << "\n=== 3. ESTADISTICAS ===" << endl;
	cout << "Ingreso total: S/ " << real_total << endl;
	cout << "Ingreso promedio: S/ " << real_promedio << endl;
	cout << "Platos que superan el promedio: " << num_sobre << endl;
	cout << "Unidades totales: " << num_unidades_totales << endl;
	cout << "Plato mas vendido: " << lista_datos[num_mas_vendido].cad_nombre << " (" << lista_datos[num_mas_vendido].num_unidades << " und)" << endl;

	// 4. Busquedas secuenciales sobre el ranking
	int num_cb;
	cout << "\n=== 4. BUSQUEDA SECUENCIAL ===" << endl;
	string cad_buscado1 = "Lomo saltado";
	string cad_buscado2 = "Pizza";
	int num_pos = buscarPorNombre(lista_ranking, cad_buscado1, num_cb);
	cout << "(a) '" << cad_buscado1 << "': ";
	if(num_pos != -1){
		cout << "puesto " << num_pos << " (" << num_cb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << num_cb << " comparaciones)" << endl;
	}
	num_pos = buscarPorNombre(lista_ranking, cad_buscado2, num_cb);
	cout << "(a) '" << cad_buscado2 << "': ";
	if(num_pos != -1){
		cout << "puesto " << num_pos << " (" << num_cb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << num_cb << " comparaciones)" << endl;
	}
	num_pos = buscarMenorLimite(lista_ranking, num_cb);
	cout << "(b) Primer plato con ingreso < S/ " << fijo_limite << ": ";
	if(num_pos != -1){
		cout << lista_ranking[num_pos - 1].cad_nombre << " en el puesto " << num_pos << " (" << num_cb << " comparaciones)" << endl;
	}
	else{
		cout << "ninguno (" << num_cb << " comparaciones)" << endl;
	}

	// 5. Conteos y escenarios extra
	cout << "\n=== 5. COMPARACIONES, INTERCAMBIOS Y PASADAS ===" << endl;
	cout << "Lista original -> Comparaciones: " << num_comp << " | Intercambios: " << num_interc << " | Pasadas: " << num_pasadas << endl;

	Plato lista_ya_ordenado[fijo_n];
	Plato lista_invertido[fijo_n];
	copiar(lista_ranking, lista_ya_ordenado);
	for(int i = 0; i < fijo_n; i++){
		lista_invertido[i] = lista_ranking[fijo_n - 1 - i];
	}
	probar("Escenario: ya ordenado", lista_ya_ordenado);
	probar("Escenario: invertido", lista_invertido);

	return 0;
}