class televison:
    def __init__(self, marca, modelo, pulgadas):
        self.marca = marca
        self.modelo = modelo
        self.pulgadas = pulgadas

    def encender(self):
        print(f"La televisión {self.marca} {self.modelo} está encendida.")

    def apagar(self):
        print(f"La televisión {self.marca} {self.modelo} está apagada.")
television1 = televison("Samsung", "QLED", 55)
television1.encender()  
television1.apagar()
class smartTV(televison):
    def __init__(self, marca, modelo, pulgadas, sistema_operativo):
        super().__init__(marca, modelo, pulgadas)
        self.sistema_operativo = sistema_operativo
        self.marca = marca
        self.modelo = modelo
        self.pulgadas = pulgadas

    def mostrar_sistema_operativo(self):
        print(f"El sistema operativo de la smart TV {self.marca} {self.modelo} es: {self.sistema_operativo}")
smart_tv1 = smartTV("LG", "OLED", 65, "webOS")
smart_tv1.mostrar_sistema_operativo()

