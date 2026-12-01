import re
def obtener_palabras(texto):
    return re.findall(r"\w+", texto)
def contar_palabras(texto):
    return len(obtener_palabras(texto))
def contar_caracteres_con_espacios(texto):
    return len(texto)
def contar_caracteres_sin_espacios(texto):
    return len("".join(texto.split()))
def contar_oraciones(texto):
    partes = re.split(r"[.!?]+", texto)
    return len([p for p in partes if p.strip()])
def longitud_promedio_palabra(texto):
    palabras = obtener_palabras(texto)
    if not palabras:
        return 0
    return round(sum(len(p) for p in palabras) / len(palabras), 2)
def longitud_promedio_oracion(texto):
    oraciones = contar_oraciones(texto)
    if oraciones == 0:
        return 0
    return round(contar_palabras(texto) / oraciones, 2)
