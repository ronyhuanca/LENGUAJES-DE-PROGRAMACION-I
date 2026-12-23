// Programa: Conversion de Numeros a Letras (version modular, 1 a 10000)
// Funcion : Convierte numeros del 1 al 10000 a palabras en espanol usando funciones modulares (unidades, decenas, centenas, miles) con switch, y muestra el resultado con un bucle for.
#include <iostream>
#include <string>
using namespace std;

string unidades(int num_n) {
    switch (num_n) {
        case 1: return "uno";
        case 2: return "dos";
        case 3: return "tres";
        case 4: return "cuatro";
        case 5: return "cinco";
        case 6: return "seis";
        case 7: return "siete";
        case 8: return "ocho";
        case 9: return "nueve";
        default: return "";
    }
}

string decenas(int num_n) {
    if (num_n < 10) return unidades(num_n);
    else if (num_n >= 10 && num_n < 20) {
        switch (num_n) {
            case 10: return "diez";
            case 11: return "once";
            case 12: return "doce";
            case 13: return "trece";
            case 14: return "catorce";
            case 15: return "quince";
            case 16: return "dieciseis";
            case 17: return "diecisiete";
            case 18: return "dieciocho";
            case 19: return "diecinueve";
            default: return "";
        }
    }
    else if (num_n >= 20 && num_n < 30) {
        if (num_n == 20) return "veinte";
        return "veinti" + unidades(num_n - 20);
    }
    else {
        int num_d_idx = num_n / 10;
        int num_u_idx = num_n % 10;
        string cad_decena_str = "";
        switch (num_d_idx) {
            case 3: cad_decena_str = "treinta"; break;
            case 4: cad_decena_str = "cuarenta"; break;
            case 5: cad_decena_str = "cincuenta"; break;
            case 6: cad_decena_str = "sesenta"; break;
            case 7: cad_decena_str = "setenta"; break;
            case 8: cad_decena_str = "ochenta"; break;
            case 9: cad_decena_str = "noventa"; break;
        }
        if (num_u_idx == 0) return cad_decena_str;
        return cad_decena_str + " y " + unidades(num_u_idx);
    }
}

string centenas(int num_n) {
    if (num_n == 100) return "cien";
    else if (num_n > 100 && num_n < 1000) {
        int num_c_idx = num_n / 100;
        int num_resto = num_n % 100;
        string cad_centena_str = "";
        switch (num_c_idx) {
            case 1: cad_centena_str = "ciento"; break;
            case 2: cad_centena_str = "doscientos"; break;
            case 3: cad_centena_str = "trescientos"; break;
            case 4: cad_centena_str = "cuatrocientos"; break;
            case 5: cad_centena_str = "quinientos"; break;
            case 6: cad_centena_str = "seiscientos"; break;
            case 7: cad_centena_str = "setecientos"; break;
            case 8: cad_centena_str = "ochocientos"; break;
            case 9: cad_centena_str = "novecientos"; break;
        }
        if (num_resto == 0) return cad_centena_str;
        return cad_centena_str + " " + decenas(num_resto);
    }
    else return decenas(num_n);
}

string miles(int num_n) {
    if (num_n == 1000) return "mil";
    else if (num_n > 1000 && num_n <= 10000) {
        int num_m_idx = num_n / 1000;
        int num_resto = num_n % 1000;
        string cad_miles_str = "";
        if (num_m_idx == 1) cad_miles_str = "mil";
        else if (num_m_idx == 10) return "diez mil";
        else cad_miles_str = unidades(num_m_idx) + " mil";
        if (num_resto == 0) return cad_miles_str;
        return cad_miles_str + " " + centenas(num_resto);
    }
    else return centenas(num_n);
}

string numeroALetra(int num_n) {
    if (num_n == 10000) return "diez mil";
    else if (num_n >= 1000 && num_n < 10000) return miles(num_n);
    else if (num_n >= 1 && num_n < 1000) return centenas(num_n);
    else return "Numero fuera de rango";
}

int main() {
    for (int i = 1; i <= 10000; i++) {
        cout << i << ": " << numeroALetra(i) << endl;
    }
    return 0;
}
