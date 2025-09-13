#Ingrese el nombre del trabajador, su sueldo básico y el número de hijos, se debera mostrar su bonificación y el sueldo final. Tenga en cuenta que la empresa está dando una bonificación del 7% del sueldo básico sólo en el caso el trabajor tuviese hijos
nombre = input ("Ingrese su nombre: ")

sueldob = float (input("Digite su sueldo básico: "))

hijos = int(input("Digite el número de hijos: "))

if hijos >= 1:
    bonificacion = sueldob * 0.07
else:
    bonificacion = 0

sueldof = sueldob + bonificacion

print (nombre," su sueldo final es: ",sueldof,", por tener: ",hijos)