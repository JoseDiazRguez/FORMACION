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
# 15. ¿Cuál es el carácter en el índice 0 en la cadena Coding For All ?
# 16. ¿Cuál es el último índice de la cadena Coding For All ?
# 17. ¿Qué carácter se encuentra en el índice 10 de la cadena "Coding For All"?
# 18. Crea un acrónimo o una abreviatura para el nombre 'Python para todos'.
# 19. Crea un acrónimo o una abreviatura para el nombre "Coding For All".
# 20. Utilice el índice para determinar la posición de la primera aparición de C en Coding For All.
# 21. Utilice el índice para determinar la posición de la primera aparición de F en Coding For All.
# 22. Utilice rfind para determinar la posición de la última aparición de l en Coding For All People.
# 23. Utilice la función de índice o de búsqueda para encontrar la posición de la primera aparición de la palabra "because" en la siguiente oración: "No se puede terminar una oración con because porque because es una conjunción".
# 24. Utilice rindex para encontrar la posición de la última aparición de la palabra because en la siguiente oración: 'No se puede terminar una oración con because porque because es una conjunción'.
# 25. Elimina la frase "porque porque porque" de la siguiente oración: "No puedes terminar una oración con porque porque porque es una conjunción".
# 26. Encuentra la posición de la primera aparición de la palabra 'because' en la siguiente oración: 'No puedes terminar una oración con because porque because es una conjunción'.
# 27. Elimina la frase "porque porque porque" de la siguiente oración: "No puedes terminar una oración con porque porque porque es una conjunción".
# 28. ¿'Coding For All' comienza con la subcadena Coding ?
# 29. ¿"Coding For All" termina con una subcadena "coding" ?
# 30. ' Codificación para todos ', elimina los espacios finales izquierdo y derecho en la cadena dada.
# 31. ¿Cuál de las siguientes variables devuelve True cuando usamos el método isidentifier()?
#   - 30DaysOfPython
#   - treinta días de Python
# 32. La siguiente lista contiene los nombres de algunas bibliotecas de Python: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Une la lista con una cadena de hash con espacios.
# 33. Utilice la secuencia de escape de nueva línea para separar las siguientes oraciones.
#   - I am enjoying this challenge.
#   - I just wonder what is next.
# 34. Utilice una secuencia de escape de tabulación para escribir las siguientes líneas.
#   -  Name      Age     Country   City
#   - Asabeneh  250     Finland   Helsinki
# 35. Utilice el método de formato de cadena para mostrar lo siguiente:
#   - radius = 10
#   - area = 3.14 * radius ** 2
#   - The area of a circle with radius 10 is 314 meters square.
# 36. Realice lo siguiente utilizando métodos de formato de cadena:
#   - 8 + 6 = 14
#   - 8 - 6 = 2
#   - 8 * 6 = 48
#   - 8 / 6 = 1.33
#   - 8 % 6 = 2
#   - 8 // 6 = 1
#   - 8 ** 6 = 262144