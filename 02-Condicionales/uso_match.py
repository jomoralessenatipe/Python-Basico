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
