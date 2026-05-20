# ============================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación - Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 5: Control de horas semanales por recurso
# ============================================================

# --- DATOS INICIALES ---
# Matriz con formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo = [
    ["Ana García",    8, 9, 10, 8, 9],
    ["Carlos López",  7, 8,  8, 7, 8],
    ["María Torres",  9, 9,  9, 9, 9],
    ["Juan Pérez",    6, 7,  8, 6, 7]
]

# Constante: umbral de horas estándar semanales
UMBRAL_HORAS = 40


# --- MÓDULO (FUNCIÓN) ---
def calcular_jornada(horas_dias):
    """
    Calcula el total de horas semanales de un recurso
    y clasifica su jornada laboral.

    Parámetros:
        horas_dias (list): lista con las horas trabajadas
                           de lunes a viernes.

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total = 0
    for horas in horas_dias:
        total = total + horas

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# --- SALIDA: INFORME ---
print("=" * 50)
print("   INFORME DE HORAS SEMANALES DEL EQUIPO")
print("=" * 50)
print(f"{'Nombre':<20} {'Total Horas':>12} {'Clasificación':>15}")
print("-" * 50)

for recurso in equipo:
    nombre = recurso[0]
    horas_dias = recurso[1:]          # Toma solo las horas (sin el nombre)

    total, clasificacion = calcular_jornada(horas_dias)

    print(f"{nombre:<20} {total:>12} {clasificacion:>15}")

print("=" * 50)
print("Fin del informe.")
