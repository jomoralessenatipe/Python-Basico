
class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_info(self):
        print(f"Código: {self.codigo}")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: {self.precio}")
        print(f"Stock: {self.stock}")


p1 = Producto("P001", "Laptop", 2500, 10)

p1.mostrar_info()

# Acceso directo a los atributos
print(p1.precio)

# Modificación directa
p1.precio = 2800