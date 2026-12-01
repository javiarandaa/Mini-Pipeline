import re


def limpiar_texto(texto):
    """Pasa a minusculas y quita signos de puntuacion."""
    texto = texto.lower()
    return re.sub(r"[^\w\s]", " ", texto)


def tokenizar(texto):
    """Devuelve la lista de palabras (tokens) del texto limpio."""
    return limpiar_texto(texto).split()