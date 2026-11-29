# Python — Guía de estudio: Strings (`str`)

Resumen de las operaciones y métodos incluidos en los apuntes proporcionados. Los ejemplos se pueden copiar directamente a Python.

## 1. Creación y operaciones básicas

| Sintaxis / función | ¿Qué hace? | Ejemplo | Resultado |
|---|---|---|---|
| `'...'` o `"..."` | Crea una cadena de texto (`str`). | `text = 'Python'` | `'Python'` |
| `"""..."""` | Permite escribir cadenas multilínea. | `"""Hola\nmundo"""` | Dos líneas de texto |
| `len(text)` | Devuelve el número de caracteres de la cadena. | `len('Python')` | `6` |
| `print(...)` | Muestra valores por pantalla. | `print('Hola')` | `Hola` |
| `+` | Concatena cadenas. | `'Hola' + ' mundo'` | `'Hola mundo'` |
| `str(valor)` | Convierte un valor a texto. | `str(35)` | `'35'` |
| `in` | Comprueba si una subcadena está contenida en otra (operador adicional útil). | `'th' in 'Python'` | `True` |

### Secuencias de escape

| Secuencia | ¿Qué representa? | Ejemplo |
|---|---|---|
| `\n` | Salto de línea. | `'Hola\nmundo'` |
| `\t` | Tabulación. | `'Día\tEjercicios'` |
| `\\` | Barra invertida literal (`\`). | `'C:\\Users'` |

## 2. Formato de cadenas

| Técnica | Sintaxis | ¿Cuándo utilizarla? |
|---|---|---|
| **f-string** (recomendada habitualmente) | `f'Hola, {name}'` | Interpolar variables y expresiones de forma legible. |
| f-string con decimales | `f'{a / b:.2f}'` | Mostrar un resultado con dos cifras decimales. |
| `str.format()` | `'Hola, {}'.format(name)` | Dar formato utilizando `{}` y argumentos. |
| `str.format()` con decimales | `'{:.2f}'.format(4 / 3)` | Mostrar `1.33`. |
| Formato antiguo `%` | `'Edad: %d' % age` | Código heredado; `%s` texto, `%d` entero. |
| Concatenación + `str()` | `'Edad: ' + str(age)` | Unir texto y datos no textuales tras convertirlos. |

> **Precisión:** `:.2f` muestra dos decimales **redondeando según el formato**, no siempre hacia arriba. `//` es división entera por suelo (*floor division*): redondea hacia menos infinito, no simplemente elimina los decimales cuando el resultado es negativo.

## 3. Índices, desempaquetado y *slicing*

Para los ejemplos de esta tabla: `language = 'Python'`.

| Sintaxis | ¿Qué hace? | Ejemplo | Resultado |
|---|---|---|---|
| `a, b, c, ... = text` | Desempaqueta caracteres en variables; exige que coincida su número. | `a, b, c, d, e, f = language` | `a == 'P'`, `f == 'n'` |
| `text[0]` | Accede al primer carácter (índices desde 0). | `language[0]` | `'P'` |
| `text[-1]` | Accede al último carácter. | `language[-1]` | `'n'` |
| `text[-2]` | Accede al penúltimo carácter. | `language[-2]` | `'o'` |
| `text[inicio:fin]` | Extrae desde `inicio` hasta **antes de** `fin`. | `language[0:3]` | `'Pyt'` |
| `text[inicio:]` | Extrae desde `inicio` hasta el final. | `language[3:]` | `'hon'` |
| `text[-n:]` | Obtiene los últimos `n` caracteres. | `language[-3:]` | `'hon'` |
| `text[inicio:fin:paso]` | Extrae caracteres avanzando según `paso`. | `language[0:6:2]` | `'Pto'` |
| `text[::-1]` | Invierte el orden de la cadena. | `language[::-1]` | `'nohtyP'` |

**Regla:** `secuencia[inicio:fin:paso]`. El índice `fin` es **exclusivo**.

## 4. Métodos para transformar texto

| Método | ¿Qué hace? | Ejemplo | Resultado |
|---|---|---|---|
| `capitalize()` | Pone en mayúscula el primer carácter y el resto en minúsculas. | `'hola MUNDO'.capitalize()` | `'Hola mundo'` |
| `title()` | Convierte a formato título (inicial de cada palabra en mayúscula). | `'hola a todos'.title()` | `'Hola A Todos'` |
| `swapcase()` | Invierte mayúsculas y minúsculas. | `'Hola Mundo'.swapcase()` | `'hOLA mUNDO'` |
| `replace(old, new)` | Sustituye todas las apariciones de una subcadena por otra. | `'Hola mundo'.replace('mundo', 'José')` | `'Hola José'` |
| `expandtabs(n)` | Sustituye tabulaciones por espacios según tabulaciones de ancho `n`. | `'a\tb'.expandtabs(4)` | `'a   b'` |
| `strip(chars)` | Elimina de **ambos extremos** los caracteres incluidos en `chars` (no una subcadena exacta). Sin argumentos elimina espacios de extremos. | `'...Hola...'.strip('.')` | `'Hola'` |
| `split(sep)` | Divide la cadena en una lista; sin separador, divide por espacios en blanco consecutivos. | `'Hola a todos'.split()` | `['Hola', 'a', 'todos']` |
| `'sep'.join(iterable)` | Une los elementos textuales de un iterable con un separador. | `', '.join(['HTML', 'CSS'])` | `'HTML, CSS'` |

> Los métodos de `str` **no modifican la cadena original**: devuelven una cadena nueva (o un valor de otro tipo).

### Conceptos fundamentales: objetos, variables y mutabilidad

| Concepto | Definición |
|---|---|
| Objeto | Entidad que posee identidad, tipo y valor. |
| Variable | Nombre que hace referencia a un objeto. |
| Asignación | Vincular una variable con un objeto. |
| Reasignación | Cambiar el objeto al que hace referencia una variable. |
| Mutabilidad | Capacidad de un objeto de modificar su contenido conservando su identidad. |
| Inmutabilidad | Imposibilidad de modificar el valor de un objeto una vez creado. |

#### Diferencia entre modificación y reasignación

- **Modificar un objeto:** alterar su contenido sin sustituir el objeto.
- **Reasignar una variable:** hacer que la variable pase a referenciar otro objeto.

#### Principios fundamentales

- **La inmutabilidad es una propiedad del objeto, no de la variable.**
- **Una variable no es el objeto en sí mismo, sino un nombre que lo referencia.**
- Asignar una variable a otra no implica crear una copia del objeto.
- Reasignar una variable no modifica el objeto original ni las demás variables que lo referencian.

## 5. Métodos de búsqueda y conteo

Para varios ejemplos: `text = 'Hola a todo el mundo'`.

| Método | ¿Qué hace? | Ejemplo | Resultado |
|---|---|---|---|
| `count(sub[, start[, end]])` | Cuenta ocurrencias **no solapadas** de una subcadena. | `'banana'.count('an')` | `2` |
| `count(sub, start, end)` | Cuenta dentro del tramo `[start, end)`; `end` no se incluye. | `'banana'.count('a', 2, 5)` | `2` |
| `find(sub)` | Devuelve el índice de la **primera** aparición; `-1` si no existe. | `text.find('a')` | `3` |
| `rfind(sub)` | Devuelve el índice de la **última** aparición; `-1` si no existe. | `text.rfind('a')` | `5` |
| `index(sub)` | Como `find()`, pero si no encuentra la subcadena lanza `ValueError`. | `text.index('do')` | `8` |
| `rindex(sub)` | Como `rfind()`, pero si no encuentra la subcadena lanza `ValueError`. | `text.rindex('do')` | `8` |
| `startswith(prefix)` | Comprueba si la cadena comienza por el prefijo indicado. | `text.startswith('Hol')` | `True` |
| `endswith(suffix)` | Comprueba si la cadena termina con el sufijo indicado. | `text.endswith('o')` | `True` |

**Diferencia clave:** `find()` / `rfind()` devuelven `-1` cuando no encuentran; `index()` / `rindex()` lanzan `ValueError`.

## 6. Métodos de comprobación (`is...`)

| Método | ¿Qué comprueba? | Ejemplo | Resultado |
|---|---|---|---|
| `isalnum()` | Todos los caracteres son alfanuméricos y la cadena no está vacía. No admite espacios. | `'Hola3'.isalnum()` | `True` |
| `isalpha()` | Todos los caracteres son letras y la cadena no está vacía. No admite espacios. | `'Hola'.isalpha()` | `True` |
| `isdigit()` | Todos los caracteres son dígitos (incluye ciertos Unicode como `²`). | `'²'.isdigit()` | `True` |
| `isnumeric()` | Todos los caracteres son numéricos, incluidos algunos como `½`. | `'½'.isnumeric()` | `True` |
| `isidentifier()` | La cadena tiene sintaxis de identificador Python válido. | `'thirty_days'.isidentifier()` | `True` |
| `islower()` | Todos los caracteres con distinción de mayúsculas/minúsculas están en minúscula y hay al menos uno. | `'hola_3'.islower()` | `True` |
| `isupper()` | Todos los caracteres con distinción de mayúsculas/minúsculas están en mayúscula y hay al menos uno. | `'HOLA_3'.isupper()` | `True` |

> `isidentifier()` **no comprueba si el identificador es palabra reservada**: por ejemplo, `'for'.isidentifier()` devuelve `True`, pero `for` no puede usarse como nombre de variable. Para comprobar palabras reservadas se puede usar `keyword.iskeyword()`.

## 7. Operadores utilizados en los ejemplos de formato

| Operador | Operación | Ejemplo | Resultado |
|---|---|---|---|
| `+` | Suma numérica (o concatenación de cadenas). | `4 + 3` | `7` |
| `-` | Resta. | `4 - 3` | `1` |
| `*` | Multiplicación. | `4 * 3` | `12` |
| `/` | División ordinaria (produce `float` con números normales). | `4 / 3` | `1.3333333333333333` |
| `%` | Resto de la división. | `4 % 3` | `1` |
| `//` | División por suelo (*floor division*). | `4 // 3` | `1` |
| `**` | Potencia. | `4 ** 3` | `64` |

## 8. Recordatorio rápido

| Necesidad | Utiliza |
|---|---|
| Saber la longitud | `len(text)` |
| Convertir un valor a texto | `str(valor)` |
| Insertar variables y formatear números | `f'{valor:.2f}'` |
| Buscar sin provocar error si no existe | `find()` o `rfind()` |
| Buscar y exigir que exista | `index()` o `rindex()` |
| Contar apariciones | `count()` |
| Separar una frase en palabras | `split()` |
| Unir elementos de texto | `join()` |
| Sustituir texto | `replace()` |
| Quitar caracteres en los extremos | `strip()` |
| Obtener una parte del texto | `text[inicio:fin:paso]` |
| Invertir texto | `text[::-1]` |
| Comprobar prefijo o sufijo | `startswith()` / `endswith()` |

