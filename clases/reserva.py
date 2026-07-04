# clases/reserva.py
from .excepciones_personalizadas import ErrorReserva, FechaInvalida
import uuid
from datetime import datetime

class Reserva:
    """Representa una reserva hecha por un cliente"""
    
    def __init__(self, cliente, servicio, duracion):
        self._id_reserva = str(uuid.uuid4())[:8]
        self._cliente = cliente
        self._servicio = servicio
        self._duracion = self._validar_duracion(duracion)
        self._fecha = datetime.now()
        self._estado = "PENDIENTE"
        self._costo_total = None
    
    def _validar_duracion(self, duracion):
        if duracion <= 0:
            raise FechaInvalida("La duración debe ser mayor a 0")
        if duracion > 30:
            raise FechaInvalida("La duración no puede superar 30 unidades")
        return duracion
    
    def calcular_costo(self, **kwargs):
        costo = self._servicio.calcular_costo(duracion=self._duracion, **kwargs)
        self._costo_total = costo
        return costo
    
    def confirmar(self):
        if self._estado == "CANCELADA":
            raise ErrorReserva("No se puede confirmar una reserva cancelada")
        self._estado = "CONFIRMADA"
        return True
    
    def cancelar(self):
        if self._estado == "COMPLETADA":
            raise ErrorReserva("No se puede cancelar una reserva completada")
        self._estado = "CANCELADA"
        return True
    
    def completar(self):
        if self._estado == "CANCELADA":
            raise ErrorReserva("No se puede completar una reserva cancelada")
        self._estado = "COMPLETADA"
        return True
    
    def __str__(self):
        return f"Reserva {self._id_reserva}: {self._cliente.nombre} - {self._servicio.nombre} ({self._duracion}) - Estado: {self._estado}"
    
    @property
    def id_reserva(self):
        return self._id_reserva
    
    @property
    def cliente(self):
        return self._cliente
    
    @property
    def servicio(self):
        return self._servicio
    
    @property
    def estado(self):
        return self._estado
    