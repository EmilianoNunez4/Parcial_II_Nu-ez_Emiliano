def my_slicing(cadena, inicio, fin):
    sub_string = None
    if type(cadena) == str and type(inicio) == int and type(fin) == int and fin > inicio and fin <= len(cadena):
        sub_string = ""
        for i in range(inicio, fin):
            sub_string += cadena[i]

    if sub_string == None:
        sub_string = "Estas pasando mal los parametros"

    return sub_string

def convertir_string_a_lista(cadena: str) -> list:
    nueva_lista = []
    for i in range(len(cadena)):
        nueva_lista.append(cadena[i])
    return nueva_lista

def convertir_linea_a_matriz(linea: str) -> list:
    matriz = []
    
    fila_0 = my_slicing(linea, 0, 3) 
    fila_1 = my_slicing(linea, 3, 6) 
    fila_2 = my_slicing(linea, 6, 9) 

    matriz.append(convertir_string_a_lista(fila_0))
    matriz.append(convertir_string_a_lista(fila_1))
    matriz.append(convertir_string_a_lista(fila_2))

    return matriz

def mostrar_matriz(matriz: list):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(f"{matriz[i][j]:>4}", end="")
        print("")