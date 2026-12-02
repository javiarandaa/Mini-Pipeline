from collections import Counter
palabras_comunes = {
    "el", "la", "los", "las", "un", "una", "unos", "unas",
    "de", "del", "al", "y", "o", "u", "e", "a", "en", "con",
    "por", "para", "que", "se", "su", "sus", "es", "son",
    "lo", "le", "les", "me", "te", "mi", "tu", "como",
    "pero", "mas", "si", "no", "ya", "muy", "este", "esta",
}
def filtrar_palabras_comunes(tokens):
    return [t for t in tokens if t not in palabras_comunes]
def calcular_token(tokens):
    if not tokens:
        return 0
    return round(len(set(tokens)) / len(tokens), 2)
def palabras_mas_frecuentes(tokens, n=5):
    return Counter(tokens).most_common(n)