from collections import Counter
palabras_comunes = {
    "el", "la", "los", "las", "un", "una", "unos", "unas",
    "de", "del", "al", "y", "o", "u", "e", "a", "en", "con",
    "por", "para", "que", "se", "su", "sus", "es", "son",
    "lo", "le", "les", "me", "te", "mi", "tu", "como",
    "pero", "mas", "si", "no", "ya", "muy", "este", "esta",
}
def filtrar_palabras_comunes(tokens):
    filtrados = []
    for t in tokens:
        if t not in palabras_comunes:
            filtrados.append(t)
    return filtrados
def calcular_token(tokens):
    if len(tokens) == 0:
        return 0
    unicas = set(tokens)
    resultado = len(unicas) / len(tokens)
    return round(resultado, 2)
def palabras_mas_frecuentes(tokens, n=5):
    contador = Counter(tokens)
    return contador.most_common(n)