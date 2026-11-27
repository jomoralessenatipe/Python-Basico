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