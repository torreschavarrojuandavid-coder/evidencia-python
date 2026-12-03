productos = []

cantidad = int(input("Cantidad de productos: "))

for i in range(cantidad):
    producto = input("Producto: ")
    productos.append(producto)

print("Lista de compras:")

for i in range(cantidad):
    print(i + 1, productos[i])