class MaquinariaVial (object):
    def __init__(self,nombre,identificador,peso,estado):
        self.nombre=nombre
        self.identificador=identificador
        self.peso=peso
        self.identificador=identificador
        
    def __str__(self):
        return self.nombre +"\n"+ self.identificador +"\n"+ self.peso +"\n"+ self.identificador
        
        
    def iniciar (self):
        print("iniciar")
        
    def detener (self):
        print("detener()")
        
    def mostrarInformación(self):
        print("Mostrar información")