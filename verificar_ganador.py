def analizar_horizontales(matriz: list):
    ganador = "Ninguno"
    
    for i in range(len(matriz)):
        primer_valor = matriz[i][0] 
        fila_valida = True
        
        for j in range(len(matriz[i])):
            if matriz[i][j] != primer_valor:
                fila_valida = False

        if fila_valida == True:
            if ganador != "Ninguno" and ganador != primer_valor:
                ganador = "Invalida"
                break
            else:
                ganador = primer_valor
            
    return ganador

def analizar_verticales(matriz: list):
    ganador = "Ninguno"
    
    for j in range(len(matriz[0])):
        primer_valor = matriz[0][j]
        columna_valida = True

        for i in range(len(matriz)):
            if matriz[i][j] != primer_valor:
                columna_valida = False
                
        if columna_valida == True:
            if ganador != "Ninguno" and ganador != primer_valor:
                ganador = "Invalida"
                break
            else:
                ganador = primer_valor
            
    return ganador

def analizar_diagonal_principal(matriz: list):
    ganador = "Ninguno"
    primer_valor = matriz[0][0]    

    if matriz[1][1] == primer_valor and matriz[2][2] == primer_valor:
        ganador = primer_valor 
                
    return ganador

def analizar_diagonal_secundaria(matriz: list):
    ganador = "Ninguno"
    primer_valor = matriz[1][1]

    if matriz[0][2] == primer_valor and matriz[2][0] == primer_valor:
        ganador = primer_valor 
        
    return ganador

def determinar_resultado_partida(matriz: list) -> str:
    ganador_horizontal = analizar_horizontales(matriz)
    ganador_vertical = analizar_verticales(matriz)
    ganador_diagonal_principal = analizar_diagonal_principal(matriz)
    ganador_diagonal_secundaria = analizar_diagonal_secundaria(matriz)
    
    if ganador_horizontal == "Ninguno" and ganador_vertical == "Ninguno" and ganador_diagonal_principal == "Ninguno" and ganador_diagonal_secundaria == "Ninguno":
        resultado = "Empate"
    elif ganador_horizontal == "X" or ganador_vertical == "X" or ganador_diagonal_principal == "X" or ganador_diagonal_secundaria == "X":
        resultado = "X"
    elif ganador_horizontal == "O" or ganador_vertical == "O" or ganador_diagonal_principal == "O" or ganador_diagonal_secundaria == "O":
        resultado = "O"
    else:
        resultado = "Invalida"
        
    return resultado