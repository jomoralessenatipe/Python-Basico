"""
COMO USAR WHILE

- Se usa cuando repetimos mientras se cumpla una condición
- Depende de una condición True/False.
- Necesita controlar la condición para evitar un bucle infinito
- Ideal cuando no sabemos exactamente cuántas repeticiones habrá.

"""
#CON FOR
#print("Numeros del 1 al 10 con for")
#for num in range(1,11):
#    print(num)
#CON WHILE
#print("Numeros del 1 al 10 con while")
#numero = 1
#while numero<11:
#    print(numero) 
#    numero +=1
#Sumar cantidades y promedio
#suma = 0        
#contador = 0
#numero = float(input("Ingrese un numero 0 para terminar:"))
#while numero !=0:
#    suma += numero
#    contador += 1
#    numero = int(input("Ingrese un numero 0 para terminar:"))
#    if contador >0:
#        promedio = suma / contador 
#    else:
#        print("No se ingreso numeros")    
#print(f"Cantidad {contador}")        
#print(f"Suma {suma}")        
#print(f"Promedio {promedio}")
#------------------------------------------
# Bucles While con control de salida según la respuesta del usuario
#------------------------------------------
suma = 0
contador = 0
continuar = "s"

while continuar == "s":
    numero = float(input("Ingrese un número: "))
    suma += numero
    contador += 1
    continuar = input("¿Desea continuar? (s/n): ")
print("Suma total:", suma)
print("Cantidad de números:", contador)