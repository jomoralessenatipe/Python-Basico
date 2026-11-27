#clave_correcta = "python123"
#intentos = 1
#while intentos <=3:#Cuando sea Verdadero
#    clave = input("Ingrese contraseña:")
#    if clave==clave_correcta:
#        print("Acceso Permitido")
#        break
#    print("Contraseña Incorrecta")
#    intentos +=1
#else:
#    print("Se agotaron los intentos")

clave_correcta = "python123"
intentos = 1
while intentos <=3:#Cuando sea Verdadero
    clave = input("Ingrese contraseña:")
    if clave==clave_correcta:
        print("Acceso Permitido")
        intentos=4
    else:
        print("Contraseña Incorrecta")
    intentos +=1
if intentos==4:
    print("Se agotaron los intentos")
