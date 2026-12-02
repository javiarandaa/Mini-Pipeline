import re
def obtener_palabras(texto):
    palabras = re.findall(r"\w+", texto)
    return palabras
def contar_palabras(texto):
    palabras = obtener_palabras(texto)
    return len(palabras)
def contar_caracteres_con_espacios(texto):
    return len(texto)
def contar_caracteres_sin_espacios(texto):
    sin_espacios = "".join(texto.split())
    return len(sin_espacios)
def contar_oraciones(texto):
    partes = re.split(r"[.!?]+", texto)
    total = 0
    for parte in partes:
        if parte.strip() != "":
            total += 1
    return total
def longitud_promedio_palabra(texto):
    palabras = obtener_palabras(texto)
    if len(palabras) == 0:
        return 0
    suma = 0
    for palabra in palabras:
        suma += len(palabra)
    promedio = suma / len(palabras)
    return round(promedio, 2)
def longitud_promedio_oracion(texto):
    oraciones = contar_oraciones(texto)
    if oraciones == 0:
        return 0
    promedio = contar_palabras(texto) / oraciones
    return round(promedio, 2)