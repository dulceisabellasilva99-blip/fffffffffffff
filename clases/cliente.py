# clases/cliente.py
from abc import ABC, abstractmethod
from .excepciones_personalizadas import DatosInvalidos
import re

# ---- CLASE ABSTRACTRA PERSONA ----
class Persona(ABC):
    """Clase base para cualquier persona en el sistema"""
    
    def __init__(self, nombre, identificacion):
        self._nombre = self._validar_nombre(nombre)
        self._identificacion = self._validar_identificacion(identificacion)
    
    def _validar_nombre(self, nombre):
        if not nombre or len(nombre) < 3:
            raise DatosInvalidos("El nombre debe tener al menos 3 caracteres")
        return nombre.strip().title()
    
    def _validar_identificacion(self, iden):
        if not iden or len(iden) < 5:
            raise DatosInvalidos("La identificación debe tener al menos 5 dígitos")
        if not iden.isdigit():
            raise DatosInvalidos("La identificación solo debe tener números")
        return iden
    
    @abstractmethod
    def mostrar_informacion(self):
        pass

# ---- CLASE CLIENTE ----
class Cliente(Persona):
    """Clase que representa a un cliente de Software FJ"""
    
    def __init__(self, nombre, identificacion, email, telefono):
        super().__init__(nombre, identificacion)
        self._email = self._validar_email(email)
        self._telefono = self._validar_telefono(telefono)
        self._historial_reservas = []
    
    def _validar_email(self, email):
        if not email:
            raise DatosInvalidos("El email no puede estar vacío")
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron, email):
            raise DatosInvalidos("Formato de email inválido")
        return email.lower()
    
    def _validar_telefono(self, telefono):
        if not telefono or len(telefono) < 7:
            raise DatosInvalidos("El teléfono debe tener al menos 7 dígitos")
        if not telefono.isdigit():
            raise DatosInvalidos("El teléfono solo debe tener números")
        return telefono
    
    def mostrar_informacion(self):
        return f"Cliente: {self._nombre} - Email: {self._email} - Teléfono: {self._telefono}"
    
    def agregar_reserva(self, id_reserva):
        self._historial_reservas.append(id_reserva)
    
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def email(self):
        return self._email
    
    @property
    def historial_reservas(self):
        return self._historial_reservas
    