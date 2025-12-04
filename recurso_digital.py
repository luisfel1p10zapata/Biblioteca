from abc import ABC, abstractmethod

class RecursoDigital(ABC):

    @abstractmethod
    def mostrar_informacion(self):
        pass

    @abstractmethod
    def calcular_costo_descarga(self):
        pass

    @abstractmethod
    def obtener_tipo(self):
        pass
