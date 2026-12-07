# Fase 5 - Evaluacion Final POA
# Problema 1: Clasificacion del nivel de compromiso


def clasificar_compromiso(duracion, clics):
    """Devuelve la clasificacion de compromiso de una sesion."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Matriz: [ID del cliente, duracion en segundos, numero de clics]
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 6],
    ["C003", 150, 7],
    ["C004", 300, 2],
    ["C005", 190, 9],
    ["C006", 60, 3]
]

print("INFORME DE COMPROMISO DE LAS SESIONES")
print("-" * 45)
print(f"{'ID del cliente':<20}{'Clasificacion':<15}")
print("-" * 45)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    clasificacion = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<20}{clasificacion:<15}")
