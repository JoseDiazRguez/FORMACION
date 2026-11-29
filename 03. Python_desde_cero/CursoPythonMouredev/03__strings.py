### Strings ###

# Strings

letter = 'P'        # Se puede poner "" o ''
print(letter)
print(len(letter))

my_string = "Mi string"                 # Se puede poner "" o ''
my_other_string = 'Mi otro String'      # Se puede poner "" o ''
print(len(my_string))
print(len(my_other_string))

# Cadenas de texto multilíneas

multiline_string = """Este es un texto escrito
en multilínea, ya que ocupa
mucho espacio."""
print(multiline_string + "\n")

### Secuencias de escape en cadenas de caracteres
# --> la barra invertida seguida de un carácter es una secuencia de escape

my_new_line_string = "Este es un String\ncon salto de línea"
print(my_new_line_string + "\n")

my_tab_string = "\tEste es un String con tabulación"
print(my_tab_string + "\n")

my_scape_string = "\tEste es un String con tabulación"

print('Dias\tTópicos\tEjercicios') # adding tab space or 4 spaces
print('Día 1\t5\t5')
print('Día 2\t6\t20')
print('Día 3\t5\t23')
print('Día 4\t1\t35')
print('Esta es una barra invertida (\\)') # Barra invertida (\ --> backslash)

### Concatenación

print(my_string + ", " + my_other_string + "\n")

### Formatear String --> de más adecuado a menos:
name, surname, age = "Jose", "Díaz", 35

# 1)  - Interpolación de cadenas / f-Strings (Python 3.6+)
print(f"Mi nombre es {name} {surname} y mi edad es {age}")

a = 4
b = 3
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')   # División con 2 decimales, redondeando hacia arriba
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')     # Número entero resultado de la división (quitándo los decimales sin redondear)
print(f'{a} ** {b} = {a ** b}')     # = a^b

# 2a) - Formato de cadena (str.format)
print("Mi nombre es {} {} y mi edad es {}".format(name, surname, age))
a = 4
b = 3
print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b))   # División con 2 decimales, redondeando hacia arriba
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))     # Número entero resultado de la división (quitándo los decimales sin redondear)
print('{} ** {} = {}'.format(a, b, a ** b))     # = a^b

# 2b) - Strings  and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area) # 2 digits after decimal
print(formated_string)

# 3) - Formato de cadena de estilo antiguo (operador %)
print("Mi nombre es %s %s y mi edad es %d" %(name, surname, age))

# 4) - También es posible, pero no aconsejado
print("Mi nombre es " + name + " " + surname + " y mi edad es " + str(age))

### Desempaquetado de caracteres

languaje = "Python"
a,b,c,d,e,f = languaje  # Desempaquetar secuencia de caracteres
print(a)    # P
print(b)    # y
print(c)    # t
print(d)    # h
print(e)    # o
print(f)    # n
print("\n")

### Acceso a caracteres en cadenas mediante índices

first_letter = languaje[0]
print(first_letter)
second_letter = languaje[1]
print(second_letter)
last_letter = languaje[len(languaje) -1]
print(last_letter)
print("\n")

# --> Si queremos comenzar desde el extremo derecho, podemos usar la indexación negativa
last_letter = languaje[-1]
print(last_letter)
second_last = languaje[-2]
print(second_letter)
print("\n")

### Segmentación de cadenas de Python
# --> Podemos dividir cadenas de texto en subcadenas

languaje = "Python"
first_three = languaje[0:3]
print(first_three)
last_three = languaje[3:6]
print(last_three)
last_three_2 = languaje[-3:]    # Otra forma de escribir las 3 últimas
print(last_three_2)
last_three_3 = languaje[3:]     # Otra forma de escribir las 3 últimas
print(last_three_3)

### Invertir una cadena

languaje = "Python"
print(languaje[::-1])

### Saltar caracteres al cortar

languaje = "Python"
pto = languaje[0:6:2]   # secuencia[inicio:fin:paso] --> paso: indica que va de dos en dos
print(pto)

### Métodos de cadena

# Convierte el primer carácter de la cadena a letra mayúscula
challenge ='hola mundo'
print(challenge.capitalize())

# Devuelve las ocurrencias de una subcadena en la cadena count(substring, start=.., end=..). 
# start es el índice inicial para el conteo y end es el último índice a contar
challenge ='Hola a todo el mundo'
print(challenge.count('o'))         # Cuenta todas las 'o'
print(challenge.count('o', 9))      # Cuenta todas las 'o' a partir del índice 9 en adelante
print(challenge.count('o', 9, 12))  # Cuenta todas las 'o' a partir del índice 9 hasta el 12

# Comprueba si una cadena termina con un carácter especificado
challenge ='Hola a todo el mundo'
print(challenge.endswith('o'))      # ¿Termina la cadena en 'o'?

# Reemplaza el carácter de tabulación con espacios
challenge ='hola\ta\ttodo\tel\tmundo'
print(challenge)
print(challenge.expandtabs(1))
print(challenge.expandtabs(3))
print(challenge.expandtabs(4))
print(challenge.expandtabs(8))
print(challenge.expandtabs())       # El tamaño de tabulación predeterminado es 8

# Devuelve el índice de la primera aparición de una subcadena
challenge ='Hola a todo el mundo'
print(challenge.find('a'))
print(challenge.find('y'))          # Si no se encuentra, devuelve -1

# Devuelve el índice de la última aparición de una subcadena
challenge ='Hola a todo el mundo'
print(challenge.rfind('a'))
print(challenge.rfind('y'))         # Si no se encuentra, devuelve -1

# Devuelve el índice más bajo de una subcadena
# - Índice inicial y final (por defecto 0 y longitud de la cadena - 1
# - Si no se encuentra la subcadena, se genera un error de tipo valueError
challenge = 'Hola a todo el mundo'
sub_string = 'do'
print(challenge.index(sub_string))
# print(challenge.index(sub_string, 19))   # valueError

# Devuelve el índice más alto de una subcadena
# - Índice inicial y final (por defecto 0 y longitud de la cadena - 1
# - Si no se encuentra la subcadena, se genera un error de tipo valueError
challenge = 'Hola a todo el mundo'
sub_string = 'do'
print(challenge.rindex(sub_string))
# print(challenge.rindex(sub_string, 19))   # valueError

# Comprueba caracteres alfanuméricos
challenge = 'Hola a todo el mundo'
print(challenge.isalnum())                  # False
challenge = 'Hola a los 3'
print(challenge.isalnum())                  # False --> 'Hola a los 3'
challenge = 'Holaalos3'
print(challenge.isalnum())                  # True  --> 'Holaalos3'

# Comprueba si todos los elementos de la cadena son caracteres alfabéticos (az y AZ)
challenge = 'Hola a todo el mundo'
print(challenge.isalpha())                  # False --> 'Hola a todo el mundo' --> el espacio no cuenta como alfabético
challenge = 'Holaatodoelmundo'
print(challenge.isalpha())                  # True  --> 'Holaatodoelmundo'

# Comprueba si todos los caracteres de una cadena son decimales (0-9)
# y algunos otros caracteres Unicode para números
challenge = 'Thirty'
print(challenge.isdigit())                  # False
challenge = '30'
print(challenge.isdigit())                  # True
challenge = '\u00B2'
print(challenge.isdigit())                  # True
num = '10.5'
print(num.isdigit())                        # False

# Comprueba si todos los caracteres de una cadena son números
# o están relacionados con números (igual que isdigit(), 
# solo que acepta más símbolos, como ½)
num = '10'
print(num.isnumeric())                      # True
num = '\u00BD'
print(num.isnumeric())                      # True
num = '½'
print(num.isnumeric())                      # True
num = '1/2'
print(num.isnumeric())                      # False

# Comprueba si un identificador es válido
# --> Verifica si una cadena es un nombre de variable válido
challenge = '30Días'
print(challenge.isidentifier())             # False --> Comienza con un número
challenge = 'thirty_days'
print(challenge.isidentifier())             # True

# Comprueba si todos los caracteres alfabéticos de la cadena son minúsculas
challenge = 'thirty_days'
print(challenge.islower())                  # True
challenge = 'Thirty_days'
print(challenge.islower())                  # False

# Comprueba si todos los caracteres alfabéticos de la cadena son mayúsculas
challenge = 'THIRTY_DAYS'
print(challenge.isupper())                  # True
challenge = 'THIRTY_Days'
print(challenge.isupper())                  # False

# Devuelve una cadena concatenada
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = ', '.join(web_tech)
print(result)

# Elimina todos los caracteres dados comenzando desde el principio y el final de la cadena
challenge = 'Hola a todo el mundo'
print(challenge.strip('oHd'))               # la a todo el mun

# Reemplaza una subcadena con una cadena dada
challenge = 'Hola a todo el mundo'
print(challenge.replace('el mundo', 'quisqui'))    # Hola a todo quisqui

# Divide la cadena, utilizando la cadena dada o un espacio como separador
challenge = 'Hola a todo el mundo'
print(challenge.split())                    # ['Hola', 'a', 'todo', 'el', 'mundo']
challenge = 'Hola, a, todo, el, mundo'
print(challenge.split(', '))                # ['Hola', 'a', 'todo', 'el', 'mundo']

# Devuelve una cadena con formato de título
challenge = 'Hola a todo el mundo'
print(challenge.title())                    # Hola A Todo El Mundo

# Convierte todos los caracteres en mayúsculas a minúsculas
# y todos los caracteres en minúscula a mayúscula
challenge = 'Hola a todo el mundo'
print(challenge.swapcase())                 # hOLA A TODO EL MUNDO

# Compruena si la cadena comienza con la cadena específica
challenge = 'Hola a todo el mundo'
print(challenge.startswith('Hol'))