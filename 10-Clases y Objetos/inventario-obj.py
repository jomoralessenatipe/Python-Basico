"""
OBJETOS
Obtener los productos que tienen stock menor a 10
"""

class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock


# Crear objetos
p1 = Producto("P001", "Laptop", 2500, 5)
p2 = Producto("P002", "Mouse", 50, 20)
p3 = Producto("P003", "Teclado", 120, 15)
p4 = Producto("P004", "Monitor", 110, 8)

# Colección de objetos
productos = [p1, p2, p3, p4]

print("========= Inventario =================")

for i in range(len(productos)):
    producto = productos[i]
    print(i, "-", producto.nombre,
          producto.precio, producto.stock, "Und")

# Obtener productos con stock menor a 10
productos_sin_stock = [
    producto.nombre
    for producto in productos
    if producto.stock < 10
]

print("\nProductos con stock menor a 10:")
print(productos_sin_stock)