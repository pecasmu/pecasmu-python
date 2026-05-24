# =====================================================================
# Autor: [LEONARDO MUÑOZ CLAROS ]
# Curso: Fundamentos de Programación 
# Fase 5 - Evaluación Final POA
# CODIGO 2301
# Problema Seleccionado: Problema 3 (Auditoría de Inventario)
# =====================================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Función encargada de aplicar la lógica de negocio para determinar
    la cantidad exacta de artículos a reabastecer.
    """
    if stock_actual < stock_minimo:
        # Se solicita la diferencia si no se cumple con el mínimo
        return stock_minimo - stock_actual
    else:
        # Si el stock es suficiente, no se pide nada
        return 0

def generar_informe_inventario(matriz_inventario):
    """
    Módulo principal para recorrer el inventario, invocar el cálculo
    y mostrar los resultados en pantalla de forma ordenada.
    """
    print("\n==================================================")
    print("        INFORME DE PEDIDOS - REABASTECIMIENTO       ")
    print("==================================================")
    print(f"{'Artículo':<20} | {'Cantidad a Solicitar':<20}")
    print("--------------------------------------------------")
    
    # Recorremos cada fila de la matriz de inventario
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamado a la función de lógica de negocio
        cantidad_final = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Formateo de salida para que la lista se vea limpia
        print(f"{nombre:<20} | {cantidad_final:<20}")
        
    print("==================================================\n")

def main():
    # Matriz inicial con 5 artículos (Requisito mínimo de la guía)
    # Formato: [Código, Nombre, Stock Actual, Stock Mínimo]
    inventario = [
        ["ART001", "Memoria NAND 64GB", 15, 50],
        ["ART002", "Cautín Profesional", 8, 5],
        ["ART003", "Malla Desoldadora", 3, 10],
        ["ART004", "Estación de Calor", 2, 2],
        ["ART005", "Multímetro Digital", 12, 10]
    ]
    
    # Ejecución del reporte
    generar_informe_inventario(inventario)

# Punto de entrada del script
if __name__ == "__main__":
    main()