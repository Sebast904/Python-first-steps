#Ingrese el nombre de un alumno y las notas de su examen parcial, examen final y promedio de prácticas; muestre el nombre del alumno y si su promedio final solo si el alumno esta aprobado

nombre = input("Ingresa tu nombre: ")

exam_f = int(input("Ingresa la nota de tu examen final: "))

exam_p = int(input("Ingresa la nota de tu examen parcial: "))

prom_practicas = int (input("Ingresa el promedio de tus practicas: "))

prom = int((exam_f*2 + exam_p + prom_practicas)/4)

if prom >= 11.5:
    print (nombre,", Estas aprobado y tu promedio final es: ", prom)
else:
    print (nombre,", Estas desaprobado")