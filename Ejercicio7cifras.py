numero = int(input("Ingrese un número: de máx, 2 cifras: "))

if 0 < numero < 10:
    relleno = 10 - numero
    print (relleno," es lo mínimo que le falta para que sea un número de 2 cifras")

if 10 < numero < 99:
    relleno = 100 - numero
    print (relleno," es lo mínimo que le falta para que sea un número de 3 cifras")