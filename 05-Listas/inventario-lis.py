"""
COMPRENSION DE LISTAS
- Obtener los productos que tiene stock menor a 10
"""
productos  = ["Laptop","Mouse","Teclado","Monitor","Memoria"]
precios  = [2500,50,120,110,130]
stock = [5,20,15,8,17]
print("=========Inventario================")
#Funcion len me indica la cantidad de items que tiene
#La Lista
for i in range(len(productos)):
    print(i, " - ", productos[i]," ",precios[i]," ",
          stock[i],"Und")

for x in range(len(productos)):
    for y in range(len(productos)-1):
        if (stock[y]>stock[y+1]):
            burbuja=productos[y]
            productos[y]=productos[y+1]
            productos[y+1]=burbuja
            burbuja=precios[y]
            precios[y]=precios[y+1]
            precios[y+1]=burbuja
            burbuja=stock[y]
            stock[y]=stock[y+1]
            stock[y+1]=burbuja
print("------------------------------ Luego de Ordenar")
for i in range(len(productos)):
    print(i, " - ", productos[i]," ",precios[i]," ",
          stock[i],"Und")

productos_sin_stock=[productos[i] for i in 
                     range(len(productos)) 
                     if stock[i] < 10]
print("------------------------------")
print("Productos con stock menor a 10 unidades: ",productos_sin_stock)
