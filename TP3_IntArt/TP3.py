#------------------------------------
#TP3 - Inteligencia Atificial
#Alumno: Sandoval Gaston
#------------------------------------

# Definimos el patrón original (una figura de ejemplo)
figura_original = [
    [0,0,1,1,1,1,1,1,0,0],
    [0,1,0,0,0,0,0,0,1,0],
    [1,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,1],
    [0,1,0,0,0,0,0,0,1,0],
    [0,0,1,1,1,1,1,1,0,0],
    [0,0,0,0,0,0,0,0,0,0]
]

# Convierte la matriz a vector y reemplaza 0 por -1
def convertir_vector(matriz):
    vector = []
    for fila in matriz:
        for valor in fila:
            vector.append(1 if valor == 1 else -1)
    return vector

figura_vector = convertir_vector(figura_original)
n = len(figura_vector)

# Calcula la matriz de pesos según la regla de Hebb
pesos = [[0]*n for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i != j:
            pesos[i][j] = figura_vector[i] * figura_vector[j]

# Ingreso del patrón con ruido
print("Ingresá tu figura con ruido (10x10, solo 0 y 1), fila por fila:")
figura_ruidosa_matriz = []
for i in range(10):
    while True:
        fila = input(f"Fila {i+1}: ").split()
        if len(fila) != 10:
            print("Debe tener exactamente 10 valores.")
            continue
        try:
            fila = [int(x) for x in fila]
            if all(x in [0,1] for x in fila):
                figura_ruidosa_matriz.append(fila)
                break
            else:
                print("Solo se permiten 0 o 1.")
        except:
            print("Entrada inválida, intentá de nuevo.")

figura_ruidosa = convertir_vector(figura_ruidosa_matriz)

# Proceso de recuperación del patrón
def recuperar_patron(patron, pesos, iteraciones=10):
    estado = patron[:]
    for _ in range(iteraciones):
        nuevo_estado = []
        for i in range(len(estado)):
            suma = sum(pesos[i][j] * estado[j] for j in range(len(estado)))
            nuevo_estado.append(1 if suma >= 0 else -1)
        if nuevo_estado == estado:
            break
        estado = nuevo_estado
    return estado

figura_recuperada = recuperar_patron(figura_ruidosa, pesos)

# Mostrar matrices
def mostrar_figura(vector):
    for i in range(10):
        fila = vector[i*10:(i+1)*10]
        print(" ".join(['1' if v==1 else '0' for v in fila]))
    print()

print("\nFigura original:")
mostrar_figura(figura_vector)
print("Figura con ruido ingresada:")
mostrar_figura(figura_ruidosa)
print("Figura recuperada:")
mostrar_figura(figura_recuperada)