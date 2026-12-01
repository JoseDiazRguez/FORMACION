import hashlib

# 1. Concatena la cadena 'Thirty', 'Days', 'Of', 'Python' en una sola cadena, 'Thirty Days Of Python'.

list = ['Thirty', 'Days', 'Of', 'Python']
print((', ').join(list))        # Thirty, Days, Of, Python
print(('').join(list))          # ThirtyDaysOfPython
print((' ').join(list))         # Thirty Days Of Python      <-- Correcta

# 2. Concatena las cadenas 'Coding', 'For' y 'All' en una sola cadena, 'Coding For All'.

list = ['Coding', 'For', 'All']
print((' ').join(list))

# 3. Declara una variable llamada company y asígnale un valor inicial "Coding For All".

company = "Coding For All"

# 4. Imprime la variable empresa usando print().

print(company)

# 5. Imprime la longitud de la cadena de la empresa usando el método len() y print().

print(len(company))

# 6. Cambia todos los caracteres a mayúsculas usando el método upper().

print(company.upper())

# 7. Cambia todos los caracteres a minúsculas usando el método lower().

print(company.lower())

# 8. Utilice los métodos capitalize(), title(), swapcase() para formatear el valor de la cadena Coding For All.

print(company.capitalize())     # Coding For all 
print(company.title())          # Codin For All
print(company.swapcase())       # cODING fOR aLL

# 9. Recorta (corta) la primera palabra de la cadena Coding For All .

print(company[7:])              # For All

# 10. Compruebe si la cadena Coding For All contiene la palabra Coding
# utilizando el método index, find u otros métodos.

sub = 'Coding'
print(company.find(sub) != -1)  # True

# 11. Reemplaza la palabra "coding" en la cadena "Coding For All" por "Python".

company_2 = company.replace('Coding','Python')
print(company_2)                # Python For All

# 12. Cambia "Python For All" por "Python para todos" usando el método replace u otros métodos.

print(company_2.replace('For All','para todos'))    # Python para todos

# 13. Divide la cadena 'Coding For All' usando el espacio como separador (split()).

print(company.split())          # ['Coding', 'For', 'All']

# 14. "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" divide la cadena en la coma.

company_2 = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(company_2.split(', '))

# 15. ¿Cuál es el carácter en el índice 0 en la cadena Coding For All?

print(company[0])

# 16. ¿Cuál es el último índice de la cadena Coding For All?

print(company[-1])

# 17. ¿Qué carácter se encuentra en el índice 10 de la cadena "Coding For All"?

print(company[10])

# 18. Crea un acrónimo o una abreviatura para el nombre 'Python para todos'.

company_2 = company.replace('Coding','Python').split()
abbreviation = company_2[0][0] + company_2[1][0] + company_2[2][0]
print(abbreviation)

# 19. Crea un acrónimo o una abreviatura para el nombre "Coding For All".

company_2 = company.split()
abbreviation = company_2[0][0] + company_2[1][0] + company_2[2][0]
print(abbreviation)

# 20. Utilice el índice para determinar la posición de la primera aparición de C en Coding For All.

print(company.find('C'))

# 21. Utilice el índice para determinar la posición de la primera aparición de F en Coding For All.

print(company.find('F'))

# 22. Utilice rfind para determinar la posición de la última aparición de l en Coding For All People.

print(company.rfind('l'))

# 23. Utilice la función de índice o de búsqueda para encontrar la posición de la primera aparición
# de la palabra "because" en la siguiente oración: "No se puede terminar una oración con because
# porque because es una conjunción".

phrase = "No se puede terminar una oración con because porque because es una conjunción"
print(phrase.find('because'))

# 24. Utilice rindex para encontrar la posición de la última aparición de la palabra because en la siguiente oración:
# 'No se puede terminar una oración con because porque because es una conjunción'.

phrase = 'No se puede terminar una oración con because porque because es una conjunción'
print(phrase.rfind('because'))

# 25. Elimina la frase "porque porque porque" de la siguiente oración:
# "No puedes terminar una oración con porque porque porque es una conjunción".

phrase = "No puedes terminar una oración con porque porque porque es una conjunción"
phrase_1 = phrase.replace("porque porque porque ","")
print(phrase_1)

# 26. ' Codificación para todos ', elimina los espacios finales izquierdo y derecho en la cadena dada.

phrase = ' Codificación para todos '
print(len(phrase))
phrase_1 = phrase.strip()
print(phrase_1)
print(len(phrase_1))

# 29. ¿Cuál de las siguientes variables devuelve True cuando usamos el método isidentifier()?
#   - 30DaysOfPython
#   - treinta días de Python

text_1 = '30DaysOfPython'
text_2 = 'treinta días de Python'
print(text_1.isidentifier())
print(text_2.isidentifier())

# 30. La siguiente lista contiene los nombres de algunas bibliotecas de Python:
# ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Une la lista con un "hash string" (almohadilla: #) con espacios.

library = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' # '.join(library))

# 31. Utilice la secuencia de escape de nueva línea para separar las siguientes oraciones.
#   - I am enjoying this challenge.
#   - I just wonder what is next.

print("- I am enjoying this challenge.\n- I just wonder what is next.")

# 32. Utilice una secuencia de escape de tabulación para escribir las siguientes líneas.
#   -  Name      Age     Country   City
#   - Asabeneh  250     Finland   Helsinki

print("- Name\tAge\tCountry\tCity\n- Asabeneh\t250\tFinland\tHelsinki")

# 33. Utilice el método de formato de cadena para mostrar lo siguiente:
#   - radius = 10
#   - area = 3.14 * radius ** 2
#   - The area of a circle with radius 10 is 314 meters square.

radius = 10
area = 3.14 * radius ** 2
print(f"The area of a circle with radius {radius} is {area} meters square.")

# 34. Realice lo siguiente utilizando métodos de formato de cadena:
#   - 8 + 6 = 14
#   - 8 - 6 = 2
#   - 8 * 6 = 48
#   - 8 / 6 = 1.33
#   - 8 % 6 = 2
#   - 8 // 6 = 1
#   - 8 ** 6 = 262144

a = 8
b = 6
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")

### Mouredev ###

# 1. Declara una variable text con la frase “Aprendiendo Python”
# y luego imprime la longitud de la cadena usando len().

text = "Aprendiendo Python"
print(len(text))

# 2. Concatena dos cadenas: “Hola” y “Python”,
# y muestra el resultado en una sola línea.

print("Hola" + " " + "Python")

# 3. Crea una cadena que incluya un salto de línea,
# y luego imprímela para ver el resultado.

text = "Hola\nMundo"
print(text)

# 4. Usa el formateo de cadenas con f-strings para
# imprimir tu nombre, apellido y edad en una cadena de texto.

name = "Jose"
surname = "Díaz"
age = 43

print(f"Mi nombre es {name} {surname} y tengo {age} años.")

# 5. Desempaqueta los caracteres de la palabra “Python” en variables separadas
# y luego imprímelos uno por uno.

text = "Python"
a,b,c,d,e,f = text
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

# 6. Extrae un “slice” de la palabra “Programación” para
# obtener los caracteres desde la posición 3 hasta la 7.

word = "Programación"
print(word[2:7])            # ogram

# 7. Invierte la cadena “Python” usando slicing y muestra el resultado.

word = "Python"
print(word[::-1])

# 8. Convierte la cadena “aprendiendo python” en mayúsculas
# usando el método adecuado e imprímela.

text = "aprendiendo python"
print(text.upper())

# 9. Cuenta cuántas veces aparece la letra “n” en la cadena
# “Programación en Python”.

text = "Programación en Python"
print(text.count("n"))

# 10. Verifica si la cadena “12345” es numérica
# usando el método adecuado e imprime el resultado.

num = "12345"
print(num.isnumeric())
