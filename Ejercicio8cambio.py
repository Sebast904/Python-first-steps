nombre = str (input("Introduce tu nombre: "))

soles =  float (input("Introduce la cantidad de soles: "))

tipo = str (input ("Introduzca el tipo de cambio (euros/dolares): "))

euros = 3.85
dolares = 2.5

if tipo == "euros":
    resultado = soles/euros

if tipo == "dolares":
    resultado = soles/dolares

print (nombre," su cambio en ",tipo," sería: ", resultado)


