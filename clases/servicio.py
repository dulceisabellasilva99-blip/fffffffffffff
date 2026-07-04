# clases/servicio.py
from abc import ABC, abstractmethod
from .excepciones_personalizadas import ServicioNoDisponible

class Servicio(ABC):
    """Clase abstracta que define qué es un servicio"""
    
    def __init__(self, id_servicio, nombre, precio_base, disponible=True):
        self._id_servicio = id_servicio
        self._nombre = nombre
        self._precio_base = self._validar_precio(precio_base)
        self._disponible = disponible
    
    def _validar_precio(self, precio):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        return round(precio, 2)
    
    @abstractmethod
    def calcular_costo(self, **kwargs):
        pass
    
    @abstractmethod
    def describir(self):
        pass
    
    def validar_disponibilidad(self):
        if not self._disponible:
            raise ServicioNoDisponible(f"El servicio {self._nombre} no está disponible")
        return True
    
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def precio_base(self):
        return self._precio_base
    
    @property
    def disponible(self):
        return self._disponible
    
    @disponible.setter
    def disponible(self, estado):
        self._disponible = estado
        