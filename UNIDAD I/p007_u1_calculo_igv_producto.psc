Algoritmo CalcularElIgvDeUnProducto
    Definir real_precio, real_igv, real_preciofinal Como Real
    
    Escribir "Ingrese el precio del producto:"
    Leer  real_precio
	
	real_igv <- real_precio * (18 / 100)
	real_preciofinal <- real_precio + real_igv
    
    Escribir "El precio del producto es:", real_precio
    Escribir "El IGV del producto es: ", real_igv
	Escribir "El precio final del producto es: ", real_preciofinal
FinAlgoritmo
