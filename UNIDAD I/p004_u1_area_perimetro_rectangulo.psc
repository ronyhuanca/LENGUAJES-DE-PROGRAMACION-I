Algoritmo AreaYPerimetroRectangulo
    Definir real_base, real_altura, real_area, real_perimetro Como Real
    
    Escribir "Ingrese la base del rectángulo:"
    Leer real_base
    
    Escribir "Ingrese la altura del rectángulo:"
    Leer real_altura
    
    real_area <- real_base * real_altura
    real_perimetro <- 2 * (real_base + real_altura)
    
    Escribir "El área del rectángulo es: ", real_area
    Escribir "El perímetro del rectángulo es: ", real_perimetro
FinAlgoritmo