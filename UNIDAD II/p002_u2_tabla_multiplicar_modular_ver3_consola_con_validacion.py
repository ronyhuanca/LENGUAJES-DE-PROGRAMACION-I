try:
    val_n = int(input("Ingresa un número entero: "))
    
    print(f"\n--- Tabla de multiplicar del {val_n} ---")
    for val_i in range(1, 11):
        print(f"{val_n} x {val_i} = {val_n * val_i}")
        
except ValueError:
    print("Por favor, ingresa un número entero válido.")
