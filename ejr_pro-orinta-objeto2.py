class armario:
    def __init__(self, color, material, altura, largura):
        self.color = color
        self.material = material
        self.altura = altura
        self.largura = largura

    def abrir(self):
        print("el armário de color",self.color," está aberto.")
    def cerrar(self):
        print("el armário de color",self.color," está cerrado.")
        
armario1 = armario("verde", "madera", 2.0, 1.5)
armario1.abrir()
armario1.cerrar()
            

class armario_cocina(armario):
    def __init__(self,color,material,altura,numero_puertas):
        super().__init__(color, material, altura, numero_puertas)
        self.numero_puertas = numero_puertas
        self.color = color
        self.material = material
        self.altura = altura
    def abrir(self):
        print("el armário de cocina de color",self.color," está abierto.")
    def mostrar_numero_puertas(self):
        print("el número de puertas del armário de cocina es:", self.numero_puertas)
    def mostrar_material(self):
        print("el material del armário de cocina es:", self.material)
    def mostrar_altura(self):
        print("el tamaño del armario de cocina es:", self.altura)        
    def cerrar(self):
        print("el armário de cocina de color",self.color," está cerrado.")   
        
armario_cocina1 = armario_cocina("blanco", "madera", 2.0, 4)
armario_cocina1.abrir()
armario_cocina1.mostrar_numero_puertas()
armario_cocina1.mostrar_material()
armario_cocina1.mostrar_altura()
armario_cocina1.cerrar() 
        