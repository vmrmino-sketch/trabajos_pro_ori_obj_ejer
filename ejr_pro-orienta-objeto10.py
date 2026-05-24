class silla:
    def __init__(self, color, material):
        self.color = color
        self.material = material

    def mostrar_info(self):
        print(f"Silla de color {self.color} y material {self.material}")
silla1 = silla("rojo", "madera")
silla1.mostrar_info()   

class sillaOficina(silla):
    def __init__(self, color, material, tipo):
        super().__init__(color, material)
        self.tipo = tipo
        self.color = color
        self.material = material

    def mostrar_tipo(self):
        print(f"Tipo de silla de oficina: {self.tipo}")
silla_oficina1 = sillaOficina("negro", "cuero", "ergonómica")
silla_oficina1.mostrar_info()
silla_oficina1.mostrar_tipo()   
