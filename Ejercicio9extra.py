nombre = str (input("Ingresa tu nombre: "))

horas = int (input ("Ingresa las horas trabajadas:"))

valor_hora = float (input ("Ingrese el valor por hora: "))

horas_normales = 8

sueldo = valor_hora*horas

if horas > 8:
    horas_extra = horas - horas_normales
    valor_horas_x = valor_hora*0.5
    sueldo = valor_hora* horas + valor_horas_x*horas_extra

print (nombre, " Su sueldo sería", sueldo, " por haber trabajado ", horas)

