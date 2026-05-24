class medias:
    def __init__(self,marca,talla,color):
        self.marca=marca
        self.talla=talla
        self.color=color
    def mostrar_info(self):
        print(f"Marca: {self.marca}, Talla: {self.talla}, Color: {self.color}") 
medias1=medias("Nike", 42, "Negro")
medias1.mostrar_info()  

class calcetines(medias):
    def __init__(self,marca,talla,color,tipo):
        super().__init__(marca,talla,color)
        self.tipo=tipo
        self.marca=marca
        self.talla=talla
        self.color=color
    def mostrar_tipo(self):
        print(f"Tipo de calcetines: {self.tipo}")
calcetines1=calcetines("adidas", 42, "Negro", "deportivos")
calcetines1.mostrar_info()  
calcetines1.mostrar_tipo()  