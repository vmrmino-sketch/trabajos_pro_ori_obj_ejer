class carro:
    def __init__(self,marca,modelo,precio):
         self.marca=marca
         self.modelo=modelo
         self.precio=precio
       
    def prender(self):
        print("el carro es de marca",self.marca)
    def apagar(self):
        print("el carro se apago")
        
camioneta1=carro("toyota","corolla año:2022",2000000)
camioneta1.prender()
camioneta1.apagar()

class Moto(carro):
    def __init__(self,marca,modelo,precio,cilindraje):
        super().__init__(marca,modelo,precio)
        self.cilindraje=cilindraje
        self.marca=marca
        self.modelo=modelo
        self.precio=precio
    def prender(self):
        print("la moto es de marca",self.marca)
    def marca_moto(self):
            print("la marca de la moto es:",self.marca)
    def modelo_moto(self):
            print("el modelo de la moto es:",self.modelo)
    def precio_moto(self):            
        print("el precio de la moto es:",self.precio)        
    def cilindraje_moto(self):
        print("el cilindraje de la moto es:",self.cilindraje)
        
moto1=Moto("yamaha","fazer año:2022",1500000,"150cc")
moto1.prender()
moto1.marca_moto()
moto1.modelo_moto()
moto1.precio_moto()
moto1.cilindraje_moto()


            
        
        
        
                    
             