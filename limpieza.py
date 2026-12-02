import re
def limpiar_texto(texto):
    texto = texto.lower()
    return re.sub(r"[^\w\s]", " ", texto)
def tokenizar(texto):
    return limpiar_texto(texto).split()