Proceso CalcularAreaElipse
    Definir real_semiejea, real_semiejeb, real_area Como Real
    
    Escribir "Ingrese el valor del semieje mayor (a): "
    Leer real_semiejea
    
    Escribir "Ingrese el valor del semieje menor (b): "
    Leer real_semiejeb
	
    real_area <- PI * real_semiejea * real_semiejeb
    
    Escribir "El área de la elipse es: ", real_area
FinProceso