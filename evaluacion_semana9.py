print("--------------------------------")

# pomenos las variables y le asignamos que el usuario escriba lo que se le pide
nombre = input("Ingrese su nombre: ")
carrera = input("Ingrese la carrera: ")

#convertimos el promedio a a decimal con el float 
promedio = float(input("Ingrese su promedio: "))


print("-----TICKET DE RESPUESTA-----")

#aqui es donde le acondicionamos 
if promedio >= 17:
    print("Nombre:", nombre)
    print("Estado: Beca de Excelencia")
    print("Monto a pagar: S/ 0")

elif promedio >= 13:
    print("Nombre:", nombre)
    print("Estado: Admitido Regular")
    print("Monto a pagar: S/ 150")

else:
    print("Nombre:", nombre)
    print("Estado: Lista de Espera")
    print("Monto a pagar: S/ 0")

print("-----------------------------")