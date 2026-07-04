# clases/servicios_especializados.py
from .servicio import Servicio
from .excepciones_personalizadas import FechaInvalida

class ReservaSalas(Servicio):
    """Servicio para reservar salas de reuniones"""
    
    def __init__(self, id_servicio, nombre, precio_base, capacidad, disponible=True):
        super().__init__(id_servicio, nombre, precio_base, disponible)
        self._capacidad = capacidad
    
    def calcular_costo(self, **kwargs):
        horas = kwargs.get('duracion', 1)
        if horas <= 0:
            raise FechaInvalida("Las horas deben ser mayores a 0")
        return self.precio_base * horas
    
    def describir(self):
        return f"Sala: {self.nombre} (Capacidad: {self._capacidad} personas) - ${self.precio_base}/hora"

class AlquilerEquipos(Servicio):
    """Servicio para alquilar equipos"""
    
    def __init__(self, id_servicio, nombre, precio_base, tipo_equipo, disponible=True):
        super().__init__(id_servicio, nombre, precio_base, disponible)
        self._tipo_equipo = tipo_equipo
    
    def calcular_costo(self, **kwargs):
        dias = kwargs.get('duracion', 1)
        impuesto = kwargs.get('impuesto', 0.19)
        if dias <= 0:
            raise FechaInvalida("Los días deben ser mayores a 0")
        return self.precio_base * dias * (1 + impuesto)
    
    def describir(self):
        return f"Equipo: {self.nombre} (Tipo: {self._tipo_equipo}) - ${self.precio_base}/día"

class AsesoriaEspecializada(Servicio):
    """Servicio de asesorías con expertos"""
    
    def __init__(self, id_servicio, nombre, precio_base, nivel_experto, disponible=True):
        super().__init__(id_servicio, nombre, precio_base, disponible)
        self._nivel_experto = nivel_experto
    
    def calcular_costo(self, **kwargs):
        horas = kwargs.get('duracion', 1)
        descuento = kwargs.get('descuento', 0)
        if horas <= 0:
            raise FechaInvalida("Las horas deben ser mayores a 0")
        if not (0 <= descuento <= 1):
            raise ValueError("El descuento debe estar entre 0 y 1")
        return self.precio_base * horas * (1 - descuento)
    
    def describir(self):
        return f"Asesoría: {self.nombre} (Nivel: {self._nivel_experto}) - ${self.precio_base}/hora"
    