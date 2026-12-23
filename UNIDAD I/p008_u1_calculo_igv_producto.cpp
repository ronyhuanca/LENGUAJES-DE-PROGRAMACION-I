// Programa: Calculo del IGV de un Producto
// Funcion : Solicita el precio base de un producto y calcula el IGV (18%) y el precio final con IGV incluido, mostrando ambos resultados.
#include <iostream>
using namespace std;

int main() {
    const double fijo_igv = 0.18;
    double real_precio_base, real_igv, real_precio_final;

    cout << "Ingrese el precio base del producto: ";
    cin >> real_precio_base;

    real_igv = real_precio_base * fijo_igv;
    real_precio_final = real_precio_base + real_igv;

    cout << "El IGV (18%) es: " << real_igv << endl;
    cout << "El precio final con IGV es: " << real_precio_final << endl;

    return 0;
}
