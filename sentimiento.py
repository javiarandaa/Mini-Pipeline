POLARIDAD = {
    "bueno": 1, "buena": 1, "excelente": 2, "feliz": 2, "amor": 2,
    "genial": 2, "bonito": 1, "bonita": 1, "gusta": 1, "alegre": 1,
    "mejor": 1, "increible": 2, "perfecto": 2, "gracias": 1,
    "malo": -1, "mala": -1, "terrible": -2, "triste": -2, "odio": -2,
    "horrible": -2, "feo": -1, "fea": -1, "peor": -1, "problema": -1,
    "dolor": -2, "miedo": -1, "pesimo": -2, "aburrido": -1,
}
def calcular_puntaje(tokens):
    puntaje = 0
    for t in tokens:
        puntaje += POLARIDAD.get(t, 0)
    return puntaje
def clasificar_sentimiento(puntaje):
    if puntaje > 0:
        return "positivo"
    elif puntaje < 0:
        return "negativo"
    else:
        return "neutro"