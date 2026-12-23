# Leer un número entero
val_n = int(input("Ingresa un número entero: "))

# Mostrar la tabla de multiplicar del 1 al 10
print(f"\nTabla de multiplicar del {val_n}:")
for val_i in range(1, 11):
    print(f"{val_n} x {val_i} = {val_n * val_i}")
