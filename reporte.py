from estadisticas import (
    contar_palabras, contar_oraciones,
    contar_caracteres_con_espacios, contar_caracteres_sin_espacios,
    longitud_promedio_palabra, longitud_promedio_oracion,
)
from limpieza import tokenizar
from nlp import filtrar_stop_words, calcular_ttr, palabras_mas_frecuentes
from sentimiento import calcular_puntaje, clasificar_sentimiento
def generar_reporte(texto):
    tokens = tokenizar(texto)
    limpios = filtrar_stop_words(tokens)
    puntaje = calcular_puntaje(tokens)
    print("--- REPORTE ---")
    print("Palabras:", contar_palabras(texto))
    print("Oraciones:", contar_oraciones(texto))
    print("Caracteres con espacios:", contar_caracteres_con_espacios(texto))
    print("Caracteres sin espacios:", contar_caracteres_sin_espacios(texto))
    print("Prom. longitud de palabra:", longitud_promedio_palabra(texto))
    print("Prom. palabras por oracion:", longitud_promedio_oracion(texto))
    print("TTR:", calcular_ttr(limpios))
    print("Top 5:", palabras_mas_frecuentes(limpios))
    print("Sentimiento:", clasificar_sentimiento(puntaje), puntaje)