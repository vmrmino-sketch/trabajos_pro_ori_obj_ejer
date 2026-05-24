class juguete:
    def __init__(self, nombre,tipo,forma):
        self.nombre = nombre
        self.tipo = tipo
        self.forma = forma
    def jugar(self):
        print(f"Juego con {self.nombre}, por que me gustan los {self.tipo} pero es {self.forma}")
juguete1 = juguete("Pelota de futbol", "deporte", "redonda")
juguete1.jugar() 
class muñeca(juguete):
    def __init__(self, nombre, tipo, forma, material):
        super().__init__(nombre, tipo, forma)
        self.material = material
        self.nombre = nombre
        self.tipo = tipo
        self.forma = forma
    def vestir(self, ropa):
        print(f"Vestir a {self.nombre} con {ropa}")
muñeca1 = muñeca("Barbie", "cuentos", "una princesa", "plástico")
muñeca1.jugar() 
muñeca1.vestir("un vestido")