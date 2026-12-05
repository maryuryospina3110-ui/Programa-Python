def calcular_y_clasificar_jornada(recurso: list, umbral_horas: float = 40.0) -> tuple[float, str]:
    """
    Calcula el total de horas semanales (lunes a viernes) de un recurso
    y clasifica su jornada laboral según el umbral establecido.

    Formato esperado de 'recurso':
    [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    horas_semanales = recurso[1:]
    total_horas = sum(horas_semanales)

    if total_horas > umbral_horas:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def procesar_matriz_recursos(matriz: list) -> None:
    """
    Recorre la matriz de recursos y muestra el nombre, total de horas
    y clasificación de la jornada de cada persona.
    """
    print("=" * 60)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS")
    print("=" * 60)

    for recurso in matriz:
        nombre = recurso[0]
        total_horas, clasificacion = calcular_y_clasificar_jornada(recurso)
        print(f"Recurso: {nombre:<15} | Total horas: {total_horas:5.1f} | Jornada: {clasificacion}")

    print("=" * 60)


if __name__ == "__main__":
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Gómez", 8, 8, 8, 8, 8],        # Total: 40 -> Horario estándar
        ["Carlos Ruiz", 9, 9, 8, 9, 8],      # Total: 43 -> Sobretiempo
        ["Laura Pérez", 7.5, 8, 8, 7.5, 7],  # Total: 38 -> Horario estándar
        ["Diego Mora", 10, 8, 9, 8, 7]       # Total: 42 -> Sobretiempo
    ]

    procesar_matriz_recursos(matriz_horas)
