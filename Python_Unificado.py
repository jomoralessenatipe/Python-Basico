
############################################################
# Archivo: 01-Variables,Constantes,Operadores\01constantes.py
############################################################

"""
Costantes son espacios de memoria que no van a 
cambiar su valor en el trasncurso del program
y se definen en mayusculas X convenciones 
"""
VALOR_IGV = 0.18
PI = 3.14
precio = input("Ingrese el precio del producto:")
can = input("Ingrese la cantidad del producto:")
#cast es convertir de un tipo a otro
subtotal = float(precio) * int(can)
#round sirve para redondear valores decimales
print(f"El Total a pagar es {round(subtotal,2)}")



############################################################
# Archivo: 01-Variables,Constantes,Operadores\02variables.py
############################################################

'''
IDENTIFICAR VARIABLES
TIPOS DE DATOS PRIMITIVAS
- CADENAS - STR
- NUMERICOS - INT - FLOAT
- LOGICAS - BOOL (TRUE-FALSE)
'''
nombre = "Juan" #STR
apellidos = 'Perez' #STR
edad = 29 #INT
activo = False #BOOL
apellidos = "RAMOS"








############################################################
# Archivo: 01-Variables,Constantes,Operadores\operadores.py
############################################################

"""
OPERADORES ARITMETICOS
Operador	Operación	Ejemplo	Resultado
+	          Suma	     5 + 2	     7
-	          Resta	     5 - 2	     3
*	          Multi	     5 * 2	    10
/	          Divi	     5 / 2	    2.5
//	          DiviEnt	 5 // 2	      2
%	          Mód 	     5 % 2	      1
**	          Potenc	 5 ** 2	     25
"""
print('HOLA DESDE PYTHON')
print("YA SE EJECUTAR UN PROGRAMA EN PYTHON")
#OPERADOR COMA SIRVE PARA CONCATENAR
print("SUMA",5 + 2)
print("RESTA",5 - 2)
print("MULTI",5 * 2)
print("DIV ENT", 5 // 2)
print("DIV DEC", 5 / 2)
print("MODULO", 5 % 2)

nombre = "Magaly"
apellido = "Gomez"
edad = 20
nombrecompleto = nombre + apellido
print(nombre,apellido)
print(nombrecompleto)
#concatenar cadenas con f-strings
print(f"Su nombre:{nombre} y a su apellido{apellido} y su edad {edad}")
print(f"Su nombre: {nombre} y su apellido: {apellido}\n"
      f"Su edad: {edad}")




############################################################
# Archivo: 01-Variables,Constantes,Operadores\operadores_comp.py
############################################################

"""
Operador	Significado	     Ejemplo
==	          Igual a	     → True
!=	          Diferente de	5 != 3 → True
>	          Mayor que	    5 > 3 → True
<	          Menor que	    5 < 3 → False
>=	          Mayor o igual	5 >= 5 → True
<=	          Menor o igual	3 <= 5 → True
"""
print(5 == 5)
print(5 != 5)
print(5 < 3)
print(3 <= 5)


############################################################
# Archivo: 02-Condicionales\concidionales.py
############################################################


#Devuelve que tipo de datos es la variable
#print(type(edad))
"""
La indentación es el espacio que se deja 
al inicio de una línea de código. 
En Python sirve para indicar qué 
instrucciones pertenecen a un bloque de 
código.
"""
#EJER01.-Comprobar si es mayor de edad
edad = int(input("Ingrese la edad:"))#P1
if edad>=18:
    print("Es Mayor de edad")
else:
    print("Es Menor de edad")
#EJER02.-Aplicar un descuento del 50 a las ventas
# mayores a 1000
ventas = float(input("Ingrese las ventas:"))
if ventas>1000:
    desc=50
else:
    desc=0
total = ventas - desc            
print(f"El Total a pagar es {round(total,2)}")
"""
Crea un programa que solicite un número entero. 
Si el número es divisible entre 2, debe mostrar 
que es par. En caso contrario, debe mostrar que es impar.
"""
num = int(input("Ingresa un número: "))

if num % 2 == 0:
    print("El número es par")
else:
    print("El número es impar")


############################################################
# Archivo: 02-Condicionales\condicionales2.py
############################################################

"""
Crea un programa que solicite el monto 
total de una compra y aplique un descuento 
según el valor de la compra:

-Si la compra es menor a S/ 100 → 
no hay descuento.
-Si la compra está entre S/ 100 and S/ 299 → 
descuento del 5%.
-Si la compra está entre S/ 300 y S/ 499 → 
descuento del 10%.
-Si la compra es de S/ 500 a más → 
descuento del 15%.

El programa debe mostrar:
-El monto de la compra.
-El descuento.
-El monto descontado.
-El total que debe pagar.

💡 Pista: necesitarás if, elif, else y 
operaciones aritméticas.
"""

compra = float(input("Ingrese el monto de compra: "))
if compra<100:
    desc=0
elif compra<300: 
    desc= 5
elif compra<500:
    desc= 10
else:
    desc = 15
totdesc = desc/100
mondesc=compra*totdesc
total=compra-mondesc
print(f"El monto de la compra es {round(compra,2):.2f} soles.")
print(f"El monto descontado es {round(mondesc,2)} soles.")
print(f"El monto total de es {round(total,2)} soles.")



############################################################
# Archivo: 02-Condicionales\condicionales_mul.py
############################################################

"""
Cuando necesitas evaluar varias condiciones utilizas
if evaluar:
  elif evaluar:
  elif evaluar:
  elif evaluar:
else  
"""
nota = float(input("Ingrese la nota:"))
if nota>=18:
    print("Excelente")
elif nota>=14:
    print("Bueno")
elif nota>=11:
    print("Aprobado")        
else:
    print("Desaprobado")    


############################################################
# Archivo: 02-Condicionales\decimales.py
############################################################

#----------------------------------------------------------
# Decimal permite representar números decimales con mayor precisión 
# que float, especialmente cuando trabajamos con 
# operaciones financieras, dinero, impuestos y cálculos contables.
#----------------------------------------------------------
from decimal import Decimal, ROUND_HALF_UP

compra = Decimal(input("Ingrese el monto de compra: "))

print(f"El monto de la compra sin redondeo es {compra} soles.")

compra = compra.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

print(f"El monto de la compra con redondeo es {compra} soles.")


############################################################
# Archivo: 02-Condicionales\operadores_ternarios.py
############################################################

"""
resultado = valor_si_verdadero if condicion else valor_si_falso
"""
edad =17
mensaje="mayor de edad" if edad>=18 else "menor de edad"
print(mensaje)

edad =17
mensaje="Menor de 15" if edad<15 else "menor de 18" if edad<18 else "menor de 21" if edad<21 else "mayor de 21"
print("Segundo mensaje: " + mensaje)


nota=11
resultado = "Aprobado" if nota>=11 else "Desaprobado"
print(resultado)

compra = 600
descuento = compra * 0.15 if compra>=500 else 0
print(descuento)

"""
Para comenzar, recomiendo usar ternarios cuando hay 
solo dos resultados posibles .Para varias condiciones 
normalmente use if / elif / else mas claro
"""


############################################################
# Archivo: 02-Condicionales\prioridad.py
############################################################

"""
Prioridad de OPERADORES
- ()
- **
- *  /  //  %
- +  -
"""
resultado1 = 2 * 4 + 5
resultado2 = 2 * (4 + 5)

print (f"El resultado de la prioridad 1 es {resultado1}")
print (f"El resultado de la priordiad 2 es {resultado2}")




############################################################
# Archivo: 02-Condicionales\uso_match.py
############################################################

"""
MATCH .- es similar a switch case de otros lenguajes de programación.
Se utiliza para evaluar una variable y ejecutar un bloque de código.
la opción por defecto se indica con case _:
no requiere break, ya que solo se ejecuta un bloque de código.
la opción por defecto siempre debe ir al final, ya que si no se cumple ninguna de las condiciones anteriores, 
se ejecutará el bloque de código de la opción por defecto.
Sintaxis:
match variable:
    case valor1:
        # bloque de código
    case valor2:
        # bloque de código
    case _:
        # bloque de código
"""
opcion = int(input("Ingrese la opcion:"))
match opcion:
    case 3:
        print("Elegiste Actualizar")    
    case 1:
        print("Elegiste Registrar")
    case 2:
        print("Elegiste Eliminar")    
    case _:
        print("Opcion Incorrecta")    



############################################################
# Archivo: 03-Bucles\buclesfor.py
############################################################

"""El Bucle For es un proceso repetitivo
que me permite iterar n veces de acuerdo
al rango que le indique
for <variable> in range(ini,fin,salto)
"""
#Mostrar Hola Mundo 5 veces
#num=int(input("Ingrese un numero de veces:"))
#for _ in range(num):
#    """CUERPO DEL BUCLE"""
#    print("Hola Mundo")
#Mostrar numeros del 1 20
#for num in range(2,21,2):
#    print(num)
#texto = "Aprendiendo Python en SENATI"
#for letra in texto:
#    print("" if letra=="n" else letra)
#Estructura de datos Listas
#frutas = ["platanos","manzanas","peras"]
#for fruta in frutas:
#    print(fruta)
#for num in range(5,21,2):
#    print(num)        
#for num in range (1,11):
#    print(num)
#    if num==5:
#        break #interrumpir el bucle
# for num in range(1,11):
#     if num==5:
#         continue
#     else:
#         print(num)        
"""
Ingresar 5 empleados con su sueldo bruto
calcular:
- El Total de la planilla
- El Promedio total 
"""    
tot = 0
emp = 0
for trab in range(1,6):
    sueldo = float(input(f"Sueldo {trab}:"))
    tot += sueldo #tot=tot+sueldo
    emp += 1 #emp=emp+1
promedio= tot / emp
print(f"El Total de sueldos es {round(tot,2)}")    
print(f"El Promedio de sueldos es {round(promedio,2)}")




############################################################
# Archivo: 03-Bucles\bucleswhile.py
############################################################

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


############################################################
# Archivo: 03-Bucles\ejercicio 2.py
############################################################

"""
Crea una lista de nombres:
nombres = ["Ana", "Pedro", "Luis", "Carlos", "María", "Juan"]
Recorre la lista utilizando for.
•	Si el nombre es "Luis", utiliza continue para no mostrarlo. 
•	Si encuentras "María", muestra "Encontramos a María" y utiliza break. 
•	Los demás nombres deben mostrarse normalmente.
"""

nombres = ["Ana", "Pedro", "Luis", "Carlos", "María", "Juan"]
for name in nombres:
    if name == "Luis":
        continue
    elif name == "María":
        print (f"{name}\nEncontramos a María")
        break
    print(name)


############################################################
# Archivo: 03-Bucles\ejercicio3.py
############################################################

productos = ["Laptop", "Mouse", "Teclado", "USB", "Monitor", "Celular"]
"""Si el producto es "USB", utiliza continue para ignorarlo. 
Si encuentras "Monitor", muestra "Producto encontrado: Monitor" y utiliza --break. 
Para los demás productos, muestra "Procesando: [producto]".
"""
for producto in productos:
    if producto=="USB":
        continue
    if producto=="Monitor":
        print(f"Producto Encontrado {producto}")
        #continue
        break
    print(f"Procesando...{producto}")


############################################################
# Archivo: 03-Bucles\ejercicio4.py
############################################################

"""
Ejercicio 3: Sueldos y aumento salarial
Una empresa tiene los siguientes sueldos:
sueldos = [1200, 1600, 1800, 2100, 2500, 2800, 3200, 4000]
Crea un programa que recorra la lista y:
•	Utilice un acumulador para calcular el total de sueldos. 
•	Utilice un contador para contar los trabajadores que ganan menos de 2000. 
•	Utilice continue para ignorar los sueldos menores a 1300. 
•	A los trabajadores que ganen entre 2000 y 3000, aplicarles un aumento del 10%. 
•	Si encuentra un sueldo de 4000, detener el recorrido utilizando break. 
"""
sueldos = [1200, 1600, 1800, 2100, 2500, 2800, 3200, 4000]
cant_sueldos=0
menos_2000=0
dosatres=0
totsue=0
for sueldo in sueldos:
    totsue += sueldo
    cant_sueldos +=1
    if sueldo<1300:
        continue
    elif sueldo<2000:
        menos_2000 += 1
    elif 3000>=sueldo and sueldo>=2000:
        dosatres += 1
        sueldo = (sueldo * 0.1) + sueldo
    elif sueldo== 4000:
        print(sueldo)
        break
    #print(sueldo)
print(f"La cantidad de sueldos calculados son {cant_sueldos}")
print(f"La cantidad de trabajadores que ganan menos de 2000 soles son {menos_2000}")
print(f"La cantidad de trabajadores que ganan entre 2000 y 3000 soles son {dosatres}")



############################################################
# Archivo: 03-Bucles\ejercicios.py
############################################################

numeros = [10, 25, 8, 40, 15, 30, 50]
for num in numeros:
    if num <10:
        continue
    print(f"Revisando {num}")
    if num ==40:
        print(f"Numero encontrado {num}")
        break
   


############################################################
# Archivo: 04-Listas\ejemplo.py
############################################################

"""
Estructura de Datos
LISTAS .- mutables
"""

notas = [] #inicializando las listas
notas = list() #Constructor
"""
La funcion append me permite añadir elementos
al final del la lista
"""
while True:
    nota = float(input("Ingrese la calificacion:"))
    notas.append(nota)
    continuar = input("Desea continuar? (si/no)")
    if continuar.lower()=="no":
        break #FALSE
promedio = sum(notas)/len(notas)    
print(f"El Promedio del aula es {round(promedio,2)}")




############################################################
# Archivo: 04-Listas\ejemplo1.py
############################################################

# for i in range(1,6):
#     print(i)
# else:
#     print("El Recorrido ok")  
# numeros = [10,20,30,40,50]
# encontrado = False #FLAG
# for numero in numeros:
#     if numero == 50:
#         encontrado=True
#         break
# if encontrado: #ESTO SE REALIZADA CUANDOA VARIABLE ES TRUE
#      print("EXITO")
# else:
#     print("NO EXITO")

encontrado = False
alumnos = ["Magaly","Maria","Oscar","Domini","Luis"]
alumno = input("Ingrese el alumno a buscar:")
for alu in alumnos:
    if alumno==alu:
        encontrado=True
        break
if encontrado:
    print("Alumno en clase")    
else:
    print("Alumno aun no esta en clase")    
    



############################################################
# Archivo: 04-Listas\ejemplo2.py
############################################################

clave_correcta = "python123"
intentos = 1
while intentos <=3:#Cuando sea Verdadero
    clave = input("Ingrese contraseña:")
    if clave==clave_correcta:
        print("Acceso Permitido")
        break
    print("Contraseña Incorrecta")
    intentos +=1
else:
    print("Se agotaron los intentos")



############################################################
# Archivo: 05-Listas,Diccionarios,Tuplas,Conjuntos\estructura.py
############################################################

"""
ESTRUCTURA DE DATOS .- ALMACENAR MAS DE UN DATO A LA VEZ.
- LISTAS [10,20,30...] LIST "MUTABLE"
- DICCIONARIOS {CLAVE:VALOR} DICT "MUTABLE"
- TUPLAS (10,20,30) TUPLE "INMUTABLES"
- CONJUNTOS {10,20,30} SET "MUTABLE"
"""
frutas = ["MANZANA","FRESA","UVA","ALBARICOQUE"]
#INSERTAR ELEMENTO A LA LISTA
frutas.append("GRANADILLA") #AL FINAL
frutas.insert(2,"PLATANO") #x POSICION
#ELIMINAR ELEMENTOS DE LA LISTA
frutas.pop(2) #x POSICION
frutas.remove("MANZANA") #POR EL ELEMENTO
#ACTUALIZAR UN ELEMENTO DE LA LISTA
frutas[0]="SANDIA" 
#ORDENAR LOS ELEMENTOS DE UNA LISTA
frutas.sort() #ORDENAR ASC
frutas.sort(reverse=True) #ORDENAR DESC
for fruta in frutas:
    print(fruta)

numeros = [10,20,30,40,50,60,70]
print(numeros[-1]) # 70  
print(numeros[2:4]) #[30:40]
print(numeros[:3]) #[10,20,30]

"""COMPRENSION DE LISTAS (comprehension)
Me permite crear una lista de forma
Mas corta usando un for y opcionalmente
Una Condicion
"""
valores = [] #lista vacia
for i in range(1,6):
    valores.append(i)

#Comprension de listas
numeros =[i for i in range(1,6)]
print (numeros)

nombres = ["Ana", "Pedro", "Luis", "Alejandra", "José"]
nombres_largos = [nombre for nombre in nombres 
                  if len(nombre) > 4]
print(nombres_largos)




############################################################
# Archivo: 05-Listas,Diccionarios,Tuplas,Conjuntos\inventario.py
############################################################

"""
"""
productos  = ["Laptop","Mouse","Teclado","Monitor"]
precios  = [2500,50,120,110]
stock = [5,20,15,8]
print("=========Inventario================")
#Funcion len me indica la cantidad de items que tiene
#La Lista
for i in range(len(productos)):
    print(productos[i]," ",precios[i]," ",
          stock[i],"Und")

productos_sin_stock=[productos[i] for i in 
                     range(len(productos)) 
                     if stock[i] < 10]
print(productos_sin_stock)
"""
COMPRENSION DE LISTAS
- Obtener los productos que tiene stock menor a 10
"""




############################################################
# Archivo: 06-Diccionarios\diccionarios.py
############################################################

"""
Un diccionario es una estructura de datos 
que permite almacenar 
información mediante pares de clave : valor.
"""
alumnos = {
          "nombre":"Carlos",
          "apellido":"Gomez",
          "edad":19
          }
# print(alumnos["apellido"])
# print(alumnos["edad"])
# print(alumnos["nombre"])
# for clave,valor in alumnos.items():
#     print(f"{clave} - {valor}")

# for clave in alumnos.keys():
#     print(f"{clave}")

for valor in alumnos.values():
     print(f"{valor}")    
""""ITEMS .- ME PERMITE OBTENER LA CLAVE Y EL VALOR
KEYS.-ME DEVUELVE LA CLAVE DE UN ITEM
VALUES.-ME DEVUELVE EL VALOR DE UN ITEM
"""



############################################################
# Archivo: 06-Diccionarios\pybot.py
############################################################

chatbot = {
    "hola": "¡Hola! ¿Cómo estás?",
    "como estas": "Estoy muy bien, gracias por preguntar",
    "como te llamas": "Me llamo PYBOT",
    "que puedes hacer": "Conversar contigo",
    "adios": "¡Hasta luego! Que tengas un buen día",
    "python":"claro puedo ayudarte en python"
}

print("🤖 PyBot: ¡Hola!")
print("Escribe 'adios' para terminar.")
while True:
    mensaje = input("Tú: ")
    if mensaje == "adios":
        print("🤖 PyBot:", chatbot["adios"])
        break
    elif mensaje in chatbot:
        print("🤖 PyBot:", chatbot[mensaje])
    else:
        print("🤖 PyBot: No entiendo tu mensaje")


############################################################
# Archivo: 06-Diccionarios\sis_notas.py
############################################################

notas = {
    "Ana":[15,18,16],
    "Luis":[10,11,11],
    "Carlos":[12,8,7],
    "Maria":[2,17,20],
}
"""Mostrar el Alumno y sus notas
"""
for alumno,lista_notas in notas.items():
    promedio = sum(lista_notas) / len(lista_notas)
    print(f"{alumno} Promedio es: {round(promedio,2)}")
    rpta= "Aprobado" if promedio>=10 else "Desaprobado"
    print(rpta)        



############################################################
# Archivo: 07-Conjuntos,Tuplas\conjuntoII.py
############################################################

A = {1,2,3}
B = {3,4,5}
"UNION"
#print(A.union(B))
"INTERSECCION"
print(A.intersection(B))
"DIFERENCIA"
print(A - B)
#print(A.difference(B))
"DIFERENCIA SIMETRICA"
print(A.symmetric_difference(B))


############################################################
# Archivo: 07-Conjuntos,Tuplas\conjuntos.py
############################################################

"""
- No Permite Duplicados
- No Garantiza un orden de presentacion
- No Permite acceder mediante posicions como datos[0]
- Puedes Agregar y eliminar elementos
- No Puedes guarda listas ni diccionarios directamente
"""
#valores  = {20,15,34,78,15}
#print(valores)

alumnos = ["Diego","Oscar","Luis","Maria","Magaly","Maria"]
"""
Convirtiendo la lista a conjuntos
"""
alumnos_unicos = set (alumnos)
"Agregar"
alumnos_unicos.add ("Dominique") #Agrega un elemento
alumnos_unicos.update(["Manuel","Percy"]) #Agrega varios
"Eliminar "
alumnos_unicos.remove("Percy") #Elimina item - no error
alumnos_unicos.discard("Carlos") #Discard 
print(alumnos_unicos)


############################################################
# Archivo: 07-Conjuntos,Tuplas\tuplas.py
############################################################

"""
- Es un tipo de estructura de datos (permite guardar varios
datos en una variable)
- Se define entre parentisis y se inicializa con tuple
- Es Ordenada
- Es Inmutable . unacez creada , no puedes agregar,eliminar,
ni reemplazar ningun elemento
- Su posicion empieza con 0
"""

valores = tuple()
valores = (12,34,56)
# valores.add(34)
# valores.pop(0)
# valores[0] = 23

"""
Se tiene los siguientes datos venidos
y almacenados en una tupla
poblacion = (27000,779999,4343434,434343)
por error se debe cambiar el ultimo valor
"""
poblacion=(27000,779999,4343434,434343)
"1 paso convertir de tuple a list"
lista_poblacion=list(poblacion)
"2 paso modificar el item existente"
lista_poblacion[3]=434373
"3 convertirlo a tupla nuevamente"
poblacion = tuple(lista_poblacion)
print(poblacion)


############################################################
# Archivo: 07-Conjuntos,Tuplas\tuplasII.py
############################################################

productos = "CAFE","PAN","CAFE","GALLETA","GASEOSA"
#print(type(productos)) #Averiguar que tipo d datos es la variable

"""
COMPROBAR SI UN PRODUCTO EXISTE
"""
# if "PAN" in productos:
#     print("El Producto esta disponible")
# else:
#     print("El Producto NO esta disponible")

"""
CONTAR LAS APARACIONES DE UN VALOR
print(f"Veces que aparecio la palabra cafe {productos.count("CAFE")}")
"""


"""
OBTENER LA POSICION DE LA PRIMERA CONCIDENCIA
print(f"POSICION DE PAN {productos.index("CAFE")}")
"""

"""
DESEMPAQUETAR 
SIGNIFICA ASIGNAR LOS ELEMENTOS DE UNA TUPLA A VARIABLES
INDIVIDUALES22
"""

pedido =("CAFE",2,5.50)
producto,cantidad,precio = pedido
total = precio * cantidad
print(f"Precio unitario: S/.{precio:.2f} ")
print(f"Total: S/.{total:.2f} ")



############################################################
# Archivo: 08-Funciones\ejemplo.py
############################################################

"""
Crear un progama que permita ingresar dos fechas y
Calcular cuantos dias y semanas hay entre ellas utilize
El Modulo datetime
"""
from datetime import datetime
fecha1 = input("Ingrese la primera fecha (dd/mm/aaaa):")
fecha2 = input("Ingrese la segunda fecha (dd/mm/aaaa):")
f1 = datetime.strptime(fecha1,"%d/%m/%Y")
f2 = datetime.strptime(fecha2,"%d/%m/%Y")
diferencia = abs(f2 - f1)
dias = diferencia.days
semanas = dias//7
dias_restantes = dias % 7
print(f"Los dias trabajado {dias}")
print(f"Las semanas trabajadas {semanas}")
print(f"Los dias restantes {dias_restantes}")



############################################################
# Archivo: 08-Funciones\funciones.py
############################################################

"""
UNA FUNCION ES UN BLOQUE DE CODIGO QUE PERMITE
RETORNAR UNO O MAS VALORES.SE UTILIZA PARA REUTILIZAR
EL CODIGO.
"""
def saludo():
    print("Hola dese Python")

def mensaje(msj):
    rpta = f"hola {msj} ya leei tu mensaje"    
    return rpta

#print(mensaje("Jose"))
#saludo()

"""
Crear un programa que me permita ralizar
una calculadora basica. que me muestre un menu
de opciones
"""
def calculadora(num1,num2):
    print("Menu de Opciones")
    print("================")
    print("1.-Sumar")
    print("2.-Restar")
    print("3.-Multiplicar")
    print("4.-Dividir")
    print("5.-Salir")
    opc = input("Ingrese la opcion:(1-5):")
    if opc == "1":
        res = num1 + num2
    elif opc == "2":    
        res = num1 - num2
    elif opc == "3":    
            res = num1 * num2    
    elif opc == "4":    
            res = num1 / num2        
    else:
         res = "Adios"        
    return res     

def calculadora2(a,b):
    while True:
        print("\n1.Sumar 2.Restar 3.Multiplicar 4.Dividir 5.Salir")
        op = input("Opción: ")
        if op == "5":
            break
        elif op == "1":
            res = a + b
        elif op == "2":
            res = a - b
        elif op == "3":
            res = a * b
        elif op == "4":
            res = a / b 
        else:
            print("Opción incorrecta")
            continue
        print("Resultado:", res)
        if input("¿Continuar (s/n)?: ").lower() == "n":
            break
calculadora2(12, 0)
# #print(calculadora(12,3))



############################################################
# Archivo: 08-Funciones\funciones_propias.py
############################################################

import math #Libreria importa funciones MAT
#import datetime #Libreria importa funciones FECHA
from datetime import datetime
"""VARLOR DE PI"""
print(math.pi)
"""RAIZ CUADRADA"""
print(math.sqrt(5))
"""FACTORIAL DE UN NUMERO"""
print(math.factorial(5))
"""ELIMINA DECIMALES"""
print(math.trunc(5.333))
#max(),min(),sum(),
"""FECHA Y HORA ACTUAL"""
#print(datetime.date.today())
ahora = datetime.now()
print(f"fecha {ahora}")
print(f"mes {ahora.month}")
print(f"dia {ahora.day}")
print(f"año {ahora.year}")


############################################################
# Archivo: 09-Registros\registros01.py
############################################################

"""
REGISTROS .- PERMITEN ALMACENAR DIFERENTES DATOS
RELACIONADOS A UNA MISMA ENTIDAD.

EJEMPLO: REGISTRO ALUMNO
CAMPOS:
- CODIGO
- NOMBRE
- EDAD
- CARRERA
- PROMEDIO
"""

alumno = {
    "codigo": 1001,
    "nombre": "CARLOS",
    "edad": 20,
    "carrera": "INGENIERIA DE SISTEMAS",
    "promedio": 17.5
}

print(alumno)

# ACCEDER A UN CAMPO DEL REGISTRO

print(alumno["codigo"])
print(alumno["nombre"])
print(alumno["edad"])
print(alumno["carrera"])
print(alumno["promedio"])

# ACTUALIZAR UN CAMPO

alumno["nombre"] = "PEDRO"
alumno["edad"] = 22
alumno["promedio"] = 18.5

print(alumno)

# AGREGAR UN NUEVO CAMPO

alumno["ciclo"] = 5
alumno["estado"] = "REGULAR"

print(alumno)

# ELIMINAR UN CAMPO

alumno.pop("estado")

print(alumno)

# RECORRER EL REGISTRO

for campo, valor in alumno.items():
    print(campo, ":", valor)


############################################################
# Archivo: 09-Registros\registros02.py
############################################################

# LISTA DE REGISTROS DE ALUMNOS

alumnos = [
    {
        "codigo": 1001,
        "nombre": "CARLOS",
        "edad": 20,
        "promedio": 17
    },
    {
        "codigo": 1002,
        "nombre": "ANA",
        "edad": 19,
        "promedio": 18
    },
    {
        "codigo": 1003,
        "nombre": "PEDRO",
        "edad": 21,
        "promedio": 14
    }
]

# RECORRER LOS REGISTROS

for alumno in alumnos:
    print("CODIGO:", alumno["codigo"])
    print("NOMBRE:", alumno["nombre"])
    print("EDAD:", alumno["edad"])
    print("PROMEDIO:", alumno["promedio"])
    print("----------------------")


############################################################
# Archivo: 09-Registros\registros03.py
############################################################

alumnos = []

# REGISTRAR 3 ALUMNOS
for i in range(3):

    print("REGISTRO DE ALUMNO", i + 1)

    alumno = {
        "codigo": int(input("Ingrese código: ")),
        "nombre": input("Ingrese nombre: "),
        "promedio": float(input("Ingrese promedio: "))
    }

    alumnos.append(alumno)

# MOSTRAR REGISTROS
print("\nLISTA DE ALUMNOS")

for alumno in alumnos:

    print("CODIGO:", alumno["codigo"])
    print("NOMBRE:", alumno["nombre"])
    print("PROMEDIO:", alumno["promedio"])

    if alumno["promedio"] >= 11:
        print("ESTADO: APROBADO")
    else:
        print("ESTADO: DESAPROBADO")

    print("-------------------")


############################################################
# Archivo: 10-EjerciciosEnClase\Ejercicios01.py
############################################################

# Hacer un programa que muestre los números de la serie de Fibonacci hasta un número n ingresado por el usuario. 
# La serie de Fibonacci comienza con 0 y 1, y cada número siguiente es la suma de los dos anteriores.
# 0 1 1 2 3 5 8 13 21 34 55 89 ...


############################################################
# Archivo: unir_archivos.py
############################################################

from pathlib import Path

# 1. Obtener la carpeta donde se encuentra este script
carpeta_principal = Path(__file__).parent

# 2. Nombre del archivo de salida
archivo_salida = carpeta_principal / "Python_Unificado.py"

# 3. Buscar todos los archivos .py en las subcarpetas
archivos_python = sorted(
    carpeta_principal.rglob("*.py")
)

# 4. Crear el archivo unificado
with open(archivo_salida, "w", encoding="utf-8") as archivo_final:

    for archivo in archivos_python:

        # Evitar unir el propio archivo de salida
        if archivo == archivo_salida:
            continue

        # Leer el contenido del programa
        contenido = archivo.read_text(encoding="utf-8")

        # Agregar encabezado para identificar el programa
        archivo_final.write("\n")
        archivo_final.write("#" * 60 + "\n")
        archivo_final.write(f"# Archivo: {archivo.relative_to(carpeta_principal)}\n")
        archivo_final.write("#" * 60 + "\n\n")

        # Agregar el código del programa
        archivo_final.write(contenido)
        archivo_final.write("\n\n")

print("¡Archivos unidos correctamente!")
print(f"Archivo generado: {archivo_salida.name}")

