class nevado:
    def __init__(self, nombre, altura,lugar):
        self.nombre = nombre
        self.altura = altura
        self.lugar = lugar

    def mirar(self):
        print("mira ese nevado se llama", self.nombre, "y tiene una altura de", self.altura, "y se encuentra en", self.lugar)
        
nevado1 = nevado("chimborazo", "6268m", "Ecuador") 
nevado1.mirar()
class volcan(nevado):
    def __init__(self, nombre, altura,lugar,actividad):
        super().__init__(nombre, altura,lugar)
        self.actividad = actividad

    def mirar(self):
        print("mira ese volcan se llama", self.nombre, "y tiene una altura de", self.altura, "y se encuentra en", self.lugar, "y su actividad es", self.actividad)     
volcan1 = volcan("cotopaxi", "5897m", "Ecuador", "activo")
volcan1.mirar() 
              