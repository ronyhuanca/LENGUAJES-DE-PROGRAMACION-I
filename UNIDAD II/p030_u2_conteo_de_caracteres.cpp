#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;
    string cad_texto;
    cout << "Escriba una frase:";
    getline(cin,cad_texto);
    int num_vocales=0, num_consonantes=0,num_digitos=0, num_espacios=0;
    for(char letra_c : cad_texto){
        char letra_m = tolower(letra_c);
        if(isalpha(letra_c)){
            if(letra_m == 'a' || letra_m == 'e' || letra_m == 'i' || letra_m == 'o' || letra_m == 'u')
                num_vocales++;
            else
                num_consonantes++;
        }else if (isdigit(letra_c)){
        	num_digitos++;
		}else if (isspace(letra_c)){
			num_espacios++;
		}
    }
    cout << "Vocales: " << num_vocales << endl;
    cout << "Consonantes: " << num_consonantes << endl;
    cout << "Digitos: " << num_digitos << endl;
    cout << "espacios: " << num_espacios << endl;
    return 0;
}