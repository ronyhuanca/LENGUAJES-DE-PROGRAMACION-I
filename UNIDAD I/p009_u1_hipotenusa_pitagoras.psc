Algoritmo PitagorasNormal
    Definir real_ca, real_co, real_hipotenusa Como Real
    
    Escribir "Ingrese el Cateto Adyacente (CA):"
    Leer real_ca
    
    Escribir "Ingrese el Cateto Opuesto (CO):"
    Leer real_co
    
    real_hipotenusa <- raiz(real_ca * real_ca + real_co * real_co)
    
    Escribir "La hipotenusa es: ", real_hipotenusa
FinAlgoritmo