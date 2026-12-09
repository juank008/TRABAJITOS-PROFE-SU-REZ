productos = {
    "P001": {"nombre": "Café", "precio": 2500, "existencias": 30},
    "P002": {"nombre": "Empanada", "precio": 3000, "existencias": 25},
    "P003": {"nombre": "Jugo", "precio": 4000, "existencias": 20}
}

for codigo, informacion in productos.items():
    print(codigo, "-", informacion["nombre"])

codigo = input("\nIngresa el código del producto: ").strip().upper()

if codigo in productos:
    print("\nInformación del producto:")
    print("Código:", codigo)
    print("Nombre:", productos[codigo]["nombre"])
    print("Precio:", productos[codigo]["precio"])
    print("Existencias:", productos[codigo]["existencias"])
else:
    print("El código ingresado no existe.")