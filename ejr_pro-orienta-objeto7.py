class zapatos:
    def __init__(self, marca, talla, color):
        self.marca = marca
        self.talla = talla
        self.color = color

    def mostrar_info(self):
        print(f"Marca: {self.marca}, Talla: {self.talla}, Color: {self.color}") 
zapatos1 = zapatos("Nike", 42, "Negro")
zapatos1.mostrar_info() 

class zapatillas(zapatos):
    def __init__(self, marca, talla, color, tipo):
        super().__init__(marca, talla, color)
        self.tipo = tipo
        self.marca = marca
        self.talla = talla
        self.color = color

    def mostrar_tipo(self):
        print(f"Tipo de zapatillas: {self.tipo}")   
zapatillas1 = zapatillas("adidas", 42, "Negro", "Sneakers")
zapatillas1.mostrar_info()  
zapatillas1.mostrar_tipo()  