# Mini-Pipeline
# Analizador de texto en español

Programa en Python que recibe un texto y muestra un reporte con estadísticas básicas del lenguaje y una clasificación de sentimiento. Al ejecutarlo, se escribe o se pega el texto en la terminal y el programa imprime el resultado.

## Estructura del proyecto

El código está dividido en seis archivos, cada uno con una tarea distinta:

| Archivo | Para qué sirve |
|---|---|
| `main.py` | Punto de entrada. Pide el texto al usuario y llama al reporte. |
| `reporte.py` | Junta todas las funciones y muestra los resultados en pantalla. |
| `estadisticas.py` | Conteos y promedios del texto. |
| `limpieza.py` | Limpia el texto y lo separa en tokens. |
| `nlp.py` | Filtra palabras comunes, calcula la diversidad léxica y las palabras más frecuentes. |
| `sentimiento.py` | Calcula el puntaje y clasifica el sentimiento. |

## ¿Qué muestra el reporte?

- **Palabras:** total de palabras del texto.
- **Oraciones:** total de oraciones, separadas por `.`, `!` o `?`.
- **Caracteres con y sin espacios:** longitud total del texto, contando o no los espacios.
- **Longitud promedio de palabra:** cuántas letras tiene una palabra en promedio.
- **Palabras por oración:** promedio de palabras que tiene cada oración.
- **TTR (diversidad léxica):** palabras únicas entre palabras totales. Entre más cerca de 1, más variado es el vocabulario.
- **Top 5:** las cinco palabras que más se repiten, sin contar las palabras comunes (artículos, preposiciones, etc.).
- **Sentimiento:** el texto se clasifica como positivo, negativo o neutro según un puntaje.

## Cómo funciona el sentimiento

Hay un diccionario de palabras con un valor del -2 al 2. Las palabras positivas suman, las negativas restan y las que no están en el diccionario valen 0. Se suma el puntaje de todo el texto: si el resultado es mayor a 0 es positivo, si es menor a 0 es negativo y si es 0 es neutro.

## Cómo usarlo

1. Guardar los seis archivos en la misma carpeta.
2. Abrir una terminal en esa carpeta.
3. Ejecutar:

```
python main.py
```

4. Escribir o pegar el texto cuando el programa lo pida.

## Limitaciones

- **Solo funciona bien en español.** Las listas de palabras comunes y de polaridad están en español. Con un texto en inglés, las palabras más frecuentes serán artículos y pronombres. Se puede resolver agregando palabras del otro idioma a las listas.
- **El diccionario de sentimiento es pequeño.** Tiene pocas palabras, así que un texto puede salir "neutro" aunque tenga carga emocional.
- **No detecta contexto.** Frases como "no me gusta" se cuentan como positivas, porque el programa solo mira palabras sueltas.
- **Las tildes importan.** Las palabras del diccionario están sin tilde, así que "increíble" no se reconoce como "increible".
