# clases/excepciones_personalizadas.py

class ErrorSistema(Exception):
    """Error general del sistema"""
    pass

class ErrorCliente(ErrorSistema):
    """Error relacionado con clientes"""
    pass

class ErrorServicio(ErrorSistema):
    """Error relacionado con servicios"""
    pass

class ErrorReserva(ErrorSistema):
    """Error relacionado con reservas"""
    pass

class DatosInvalidos(ErrorCliente):
    """Cuando los datos del cliente son inválidos"""
    pass

class ServicioNoDisponible(ErrorServicio):
    """Cuando un servicio no está disponible"""
    pass

class FechaInvalida(ErrorReserva):
    """Cuando la duración de la reserva es inválida"""
    pass