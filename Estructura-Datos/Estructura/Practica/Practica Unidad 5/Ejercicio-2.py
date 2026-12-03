class transformacionesClaves:
    def __init__(self,clave):
        self.clave = clave
        
    def extraccion(self):
        extraccion_clave = self.clave[1:3]
        return extraccion_clave
    
    def plegado(self):
        porciones = []
        i = 0
        while i < len(self.clave):
            porciones.append(self.clave[i:i+1])
            i += 2
        print(porciones)