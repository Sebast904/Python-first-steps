#Pedir números al usuario y sumarlo hasta que el usuario coloque un número negativo
numero = int(input("Ingrese un número: "))
i = 0
resultado = 0
while True:
    resultado = resultado + numero
    numero = int(input("Ingrese otro número: "))
    if numero < 0:
        break
    i = i + 1
print (resultado)