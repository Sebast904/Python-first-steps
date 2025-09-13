#Digite el nombre del cliente y su importe de compra, en caso que su importe sea 150 o más, se le descontará el 12%. Mostrar el descuento otorgado y el importe de compra final

nombre = input("Introduzca su nombre: ")

importe = float(input("Introduzca su importe: "))

if importe >= 150:
    descuento = importe*0.12

total = importe - descuento

print (nombre,", su importe final es: ",total," con un descuento de ",descuento)