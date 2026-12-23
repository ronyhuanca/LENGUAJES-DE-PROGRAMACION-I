#include <iostream>
using namespace std;
int main()
{
cout<< "hello word" <<endl;
string cad_correo="katerinebaldarrago@unap.edu.pe";
cout<<"longitud: "<<cad_correo.length()<<endl;
cout<<"primer caracter "<<cad_correo[0]<<endl;
cout<<"ultimo caracter "<<cad_correo[cad_correo.length()-1]<<endl;
size_t num_pos=cad_correo.find('@');
if(num_pos!=string::npos) {
	string cad_usuario=cad_correo.substr(0,num_pos);
	string cad_dominio=cad_correo.substr(num_pos+1);
	cout<<"usuario: "<<cad_usuario<<endl;
	cout<<"dominio: "<<cad_dominio<<endl;
}
string cad_saludo="hello";
cad_saludo= cad_saludo+','+"mundo";
cad_saludo +="!";
cout<<cad_saludo<<endl;
	return 0;
}