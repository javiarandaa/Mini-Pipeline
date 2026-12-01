from collections import Counter

STOP_WORDS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas",
    "de", "del", "al", "y", "o", "u", "e", "a", "en", "con",
    "por", "para", "que", "se", "su", "sus", "es", "son",
    "lo", "le", "les", "me", "te", "mi", "tu", "como",
    "pero", "mas", "si", "no", "ya", "muy", "este", "esta",
}


def filtrar_stop_words(tokens):
    """Quita las palabras vacias usando un set."""
    return [t for t in tokens if t not in STOP_WORDS]


def calcular_ttr(tokens):
    """Type-Token Ratio: palabras unicas / palabras totales."""
    if not tokens:
        return 0
    return round(len(set(tokens)) / len(tokens), 2)


def palabras_mas_frecuentes(tokens, n=5):
    """Devuelve las n palabras mas repetidas con su conteo."""
    return Counter(tokens).most_common(n)