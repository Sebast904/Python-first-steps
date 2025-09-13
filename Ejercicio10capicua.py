numero = int(input("Ingrese un número natural de 2 cifras: "))

if 10 <= numero <= 99:
    decena = numero // 10
    unidad = numero % 10

    if decena == unidad:
        print ("El número es capicua")
    else:
        print ("El número no es capicua")
else:
    print ("El número que digitó es incorrecto") 