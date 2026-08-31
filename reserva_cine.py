# Programa: Reserva de un asiento en sala de cine
# Autor: Bryan Guaman
# Descripción:
# Este programa permite reservar un asiento en una sala de cine
# de 3 filas por 4 columnas. El valor 0 representa un asiento libre
# y el valor 1 representa un asiento reservado.

# Creamos una matriz de 3 filas por 4 columnas,
# inicializada con todos los asientos libres (0).
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

# Solicitamos al usuario la fila y la columna del asiento.
fila = int(input("Ingrese la fila del asiento (0 a 2): "))
columna = int(input("Ingrese la columna del asiento (0 a 3): "))

# Verificamos que la fila y la columna estén dentro del rango permitido.
if 0 <= fila <= 2 and 0 <= columna <= 3:

    # Verificamos si el asiento está libre.
    if asientos[fila][columna] == 0:

        # Reservamos el asiento asignando el valor 1.
        asientos[fila][columna] = 1
        print("\n¡Asiento reservado correctamente!")

    else:
        print("\nEl asiento ya está reservado.")

else:
    print("\nError: la fila debe estar entre 0 y 2 "
          "y la columna entre 0 y 3.")

# Mostramos el estado completo de la sala.
print("\nEstado de la sala:")
print("     C0 C1 C2 C3")

# Se recorre la matriz utilizando dos bucles anidados.
for i in range(3):
    print(f"F{i}  ", end="")

    for j in range(4):
        print(asientos[i][j], end="  ")

    print()