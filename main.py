from verificar_ganador import *
from tratamiento_matriz import *
from archivos import *

def main():

    partidas = parser_txt("partidas.txt")
    for linea_partida in partidas:
        estadisticas["total_partidas"] += 1
        imprimir_datos("\nPartida N°", estadisticas["total_partidas"])
        
        matriz_actual = convertir_linea_a_matriz(linea_partida)
        mostrar_matriz(matriz_actual)
        
        resultado = determinar_resultado_partida(matriz_actual)
        imprimir_datos("Resultado: Ganó",resultado)
        
        if resultado == "X":
            estadisticas["X"] += 1
        elif resultado == "O":
            estadisticas["O"] += 1
        elif resultado == "Invalida":
            estadisticas["Invalida"] += 1
        else:
            estadisticas["Empates"] += 1

    imprimir_datos("\nESTADÍSTICAS FINALES", "")
    imprimir_datos("Partidas procesadas:", estadisticas["total_partidas"])
    imprimir_datos("Ganó X:", estadisticas["X"])
    imprimir_datos("Ganó O:", estadisticas["O"])
    imprimir_datos("Empates:", estadisticas["Empates"])
    imprimir_datos("Partidas Inválidas:", estadisticas["Invalida"])

if __name__ == "__main__":
    main()