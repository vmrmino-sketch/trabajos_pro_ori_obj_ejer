class poste:
    def __init__(self, altura, material):
        self.altura = altura
        self.material = material
    def mostrar(self):
        print("puedes creer que este poste tiene una altura de", self.altura, "y esta hecho de", self.material)    
poste1 = poste("5 metros", "madera")
poste1.mostrar()    

class poste_luz(poste):
    def __init__(self, altura, material, tipo_luz):
        super().__init__(altura, material)
        self.tipo_luz = tipo_luz
    def mostrar(self):
        print("puedes creer que este poste de luz tiene una altura de", self.altura, "y esta hecho de", self.material, "y su tipo de luz es", self.tipo_luz)
poste_luz1 = poste_luz("5 metros", "madera", "led")
poste_luz1.mostrar()    