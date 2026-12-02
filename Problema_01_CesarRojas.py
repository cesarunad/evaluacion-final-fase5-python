# ==============================================================================
# UNAD - Universidad Nacional Abierta y a Distancia
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# 
# Estudiante: César Andrés Rojas Páramo
# Cédula: 80.017.317
# Grupo: 737
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría Propia
# Problema Seleccionado: Problema 1 - Nivel de Compromiso de Clientes
# ==============================================================================

# Matriz inicial de datos: [ID Cliente, Duración (segundos), Número de Clics]
MATRIZ_SESIONES = [
    [22, 200, 9],  # Esperado: Alto (>180 y >8)
    [24, 30, 5],    # Esperado: Bajo (<60)
    [27, 90, 5],    # Esperado: Medio (Caso intermedio)
    [29, 120, 2],   # Esperado: Bajo (Clics <3)
    [31, 240, 10],  # Esperado: Alto (>180 y >8)
    [33, 100, 1]    # Esperado: Bajo (Clics <3)
]


def clasificar_compromiso_sesion(duracion: int, clics: int) -> str:
    """
    Clasifica el nivel de compromiso de una sesión según su duración y clics.
    
    Parámetros:
        duracion (int): Tiempo de la sesión en segundos.
        clics (int): Cantidad de clics realizados.
        
    Retorna:
        str: Nivel de compromiso ("Alto", "Bajo" o "Medio").
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_datos: list) -> None:
    """
    Recorre la matriz de sesiones e imprime el informe consolidado en consola.
    
    Parámetros:
        matriz_datos (list): Matriz bidimensional con registros de clientes.
    """
    print("=" * 65)
    print("   PLATAFORMA DIGITAL - INFORME DE NIVEL DE COMPROMISO DE CLIENTES")
    print("=" * 65)
    print(f"{'ID CLIENTE':<15} | {'DURACIÓN (SEG)':<18} | {'CLICS':<10} | {'COMPROMISO':<12}")
    print("-" * 65)
    
    contador_alto = 0
    contador_medio = 0
    contador_bajo = 0

    for fila in matriz_datos:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        
        nivel = clasificar_compromiso_sesion(duracion, clics)
        
        if nivel == "Alto":
            contador_alto += 1
        elif nivel == "Medio":
            contador_medio += 1 
        else:
            contador_bajo += 1
            
        print(f"{id_cliente:<15} | {duracion:<18} | {clics:<10} | {nivel:<12}")
        
    print("-" * 65)
    print("RESUMEN ESTADÍSTICO:")
    print(f" • Clientes con Compromiso ALTO:  {contador_alto}")
    print(f" • Clientes con Compromiso MEDIO: {contador_medio}")
    print(f" • Clientes con Compromiso BAJO:  {contador_bajo}")
    print("=" * 65 + "\n")


def main():
    """Función principal de ejecución del programa."""
    generar_informe_compromiso(MATRIZ_SESIONES)


if __name__ == "__main__":
    main()