#Digite 2 números enteros diferentes, muestre el mayor

numero1 = int(input("Ingresa el primer número entero: "))

numero2 = int(input("Ingresa el segundo número entero: "))

if numero1 > numero2:
    mayor = numero1
else:
    mayor = numero2

print ("El número mayor es: ", mayor)