"""
DICCIONARIOS
Obtener los productos que tienen stock menor a 10
"""

productos = [
    {"nombre": "Laptop", "precio": 2500, "stock": 5},
    {"nombre": "Mouse", "precio": 50, "stock": 20},
    {"nombre": "Teclado", "precio": 120, "stock": 15},
    {"nombre": "Monitor", "precio": 110, "stock": 8}
]

print("========= Inventario =================")

for i in range(len(productos)):
    print(i, "-", productos[i]["nombre"],
          productos[i]["precio"],
          productos[i]["stock"], "Und")

print("---------------------------------------")

for x in range(len(productos)):
    for y in range(len(productos)-1):
        if productos[y]["nombre"] > productos[y+1]["nombre"]:
            burbuja=productos[y]
            productos[y]=productos[y+1]
            productos[y+1]=burbuja

for i in range(len(productos)):
    print(i, "-", productos[i]["nombre"],
          productos[i]["precio"],
          productos[i]["stock"], "Und")

print("---------------------------------------")

# Obtener productos con stock menor a 10
productos_sin_stock = [
    producto["nombre"]
    for producto in productos
    if producto["stock"] < 10
]

print("\nProductos con stock menor a 10:")
print(productos_sin_stock)

