numero = int(input("Ingrese un numero: "))

if numero % 2 != 0:

    print("El numero no es par")
else:
    if numero > 0 and numero % 2 == 0:

        print ("El número es par positivo")
    else:

        print ("El número es par negativo")