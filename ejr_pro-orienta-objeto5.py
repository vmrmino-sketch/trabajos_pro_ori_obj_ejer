class licuadora:
    def __init__(self, marca, modelo, precio, potencia):
        self.marca = marca
        self.modelo = modelo
        self.precio = precio
        self.potencia = potencia
    def licuar(self, ingrediente):
        print(f"Licuar {ingrediente} con potencia de {self.potencia}W")
licuadora1 = licuadora("Oster", "Xpert Series", 150, 1000)
print(licuadora1.marca)
print(licuadora1.modelo)
print(licuadora1.precio)
print(licuadora1.potencia)
licuadora1.licuar("frutas")

class batidora(licuadora):
    def __init__(self, marca, modelo, precio, potencia, velocidad):
        super().__init__(marca, modelo, precio, potencia)
        self.velocidad = velocidad
        self.marca = marca
        self.modelo = modelo
        self.precio = precio
        self.potencia = potencia
    def batir(self, ingrediente):
        print(f"Batir {ingrediente} a velocidad {self.velocidad}")
batidora1 = batidora("KitchenAid", "Artisan", 300, 500, "alta")
print(batidora1.marca)
print(batidora1.modelo)
print(batidora1.precio)
print(batidora1.potencia)   
batidora1.batir("crema")  