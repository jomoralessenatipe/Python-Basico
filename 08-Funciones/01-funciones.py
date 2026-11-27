"""
UNA FUNCION ES UN BLOQUE DE CODIGO QUE PERMITE
RETORNAR UNO O MAS VALORES.SE UTILIZA PARA REUTILIZAR
EL CODIGO.
"""
def saludo():
    print("función: saludo()")
    print("Hola dese Python")

def mensaje(msj):
    print("función: mensaje(msj)")
    rpta = f"hola {msj} ya leeí tu mensaje"    
    return rpta

saludo()
print(mensaje("Jose"))

"""
Crear un programa que me permita ralizar
una calculadora basica. que me muestre un menu
de opciones
"""
def calculadora(num1,num2, opc):
    if opc == 1:
        res = num1 + num2
    elif opc == 2:    
        res = num1 - num2
    elif opc == 3:    
            res = num1 * num2    
    elif opc == 4:    
            res = num1 / num2        
    else:
         res = "Adios"        
    return res     

def ejecutarCalculadora():
    opc=0
    while opc<=5:
        print("Menu de Opciones")
        print("================")
        print("1.-Sumar")
        print("2.-Restar")
        print("3.-Multiplicar")
        print("4.-Dividir")
        print("5.-Salir")
        opc = int(input("Opción: "))
        if opc == 5:
            break
        else:
            if opc > 4 :
                print("                   *** Opción incorrecta")
                opc=0
                continue
        num1 = float(input("Ingrese valor 1: "))
        num2 = float(input("Ingrese valor 2: "))
        print("                      Resultado:", calculadora(num1, num2, opc))
ejecutarCalculadora()
