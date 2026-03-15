from modelos.vehiculos import Vehiculos
class GarajeServicio:
    def __init__(self):
        self.vehiculos=[]
        
    def agregar_vehiculo(self,placa,marca,propietario):
        vehiculo= Vehiculos(placa,marca,propietario)
        self.vehiculos.append(vehiculo)
    def listar_vehiculos(self):
        return self.vehiculos