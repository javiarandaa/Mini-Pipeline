import re
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r"[^\w\s]", " ", texto)
    return texto
def tokenizar(texto):
    texto_limpio = limpiar_texto(texto)
    tokens = texto_limpio.split()
    return tokens