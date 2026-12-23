#include <iostream>

using namespace std;

int main()
{
    cout<<"Hello World"<<endl;
    string cad_texto;
    cout<<"Escriba una frase: "<<endl;
    getline(cin,cad_texto);
    int num_vocales=0, num_conosonantes=0, num_digitos=0, num_espaios=0;
    for(char letra_c : cad_texto){
        char letra_m=tolower(letra_c);
        if(isalpha(letra_c)){
            if( letra_m=='a' || letra_m=='e' || letra_m=='i' || letra_m=='o' || letra_m=='u')
                num_vocales++;
            else
                num_conosonantes++;
        }
    }
    cout<<"Vocales "<<num_vocales<<endl;
    cout<<"Conosonantes "<<num_conosonantes<<endl;

    return 0;
}