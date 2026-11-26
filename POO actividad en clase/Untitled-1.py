class producto:
    def _init_(self, codigo, nombre, precio, cantidad):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def mostrar_informacion(self):
        print("Código", self.codigo)
        print("Nombre", self.nombre)
        print("Precio", self.cantidad)
        print("Cantidad", self.cantidad)
    
    def actualizar_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    def aumentar_existencias(self, cantidad):
        if cantidad > 0:
            self.cantidad += cantidad
producto1 = Producto(101, "Teclado", 80000, 10)
producto2 = Producto(102, "Mouse", 45000, 15)

producto1.mostrar_informacion()
producto2.mostrar_informacion()
producto1.actualizar_precio(85000)
producto2.aumentar_existencias(5)