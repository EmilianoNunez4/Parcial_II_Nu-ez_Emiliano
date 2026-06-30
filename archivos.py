estadisticas = {
    "X": 0,
    "O": 0,
    "Empates": 0,
    "partidas": 0,
    "Invalida": 0,
    "total_partidas": 0
}

def parser_txt(path: str) -> list:
    lista_partidas = []
    
    with open(path, "r") as archivo:
        for linea in archivo:
            registro = linea.split(",")
            linea_partida = registro[0]
            lista_partidas.append(linea_partida)
                
    return lista_partidas

def imprimir_datos(mensaje, variable, mensaje_opcional = None):
    if mensaje_opcional:
        print(f"{mensaje} {variable} {mensaje_opcional}")
    else:
        print(f"{mensaje} {variable}")
