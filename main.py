# main.py
from clases.cliente import Cliente
from clases.servicios_especializados import ReservaSalas, AlquilerEquipos, AsesoriaEspecializada
from clases.reserva import Reserva
from clases.excepciones_personalizadas import *
from utils.logger import log_info, log_error

def probar_sistema():
    """Función que prueba el sistema con varios casos"""
    log_info("=== INICIO DE PRUEBAS ===")
    
    print("\n" + "="*60)
    print(" SISTEMA DE GESTIÓN SOFTWARE FJ")
    print("="*60)
    
    clientes = []
    servicios = []
    reservas = []
    
    # ---- 1. REGISTRO DE CLIENTES ----
    print("\n REGISTRO DE CLIENTES")
    print("-" * 40)
    
    datos_clientes = [
        ("Ana Pérez", "12345678", "ana@email.com", "3001234567"),
        ("Carlos Gómez", "98765432", "carlos@gmail.com", "3117654321"),
        ("", "11111111", "test@test.com", "2222222"),  # Inválido
        ("Juan", "123", "juan@mail.com", "5555555"),    # Inválido
        ("María López", "45678912", "maria@", "3109876543")  # Inválido
    ]
    
    for nombre, iden, email, tel in datos_clientes:
        try:
            cliente = Cliente(nombre, iden, email, tel)
            clientes.append(cliente)
            print(f" Cliente registrado: {cliente.nombre}")
            log_info(f"Cliente registrado: {cliente.nombre}")
        except DatosInvalidos as e:
            print(f" Error: {e}")
            log_error(f"Error con cliente {nombre}", e)
    
    print(f"\nTotal clientes registrados: {len(clientes)}")
    
    # ---- 2. REGISTRO DE SERVICIOS ----
    print("\n REGISTRO DE SERVICIOS")
    print("-" * 40)
    
    try:
        servicio_sala = ReservaSalas("S001", "Sala Ejecutiva", 50.00, 10)
        servicios.append(servicio_sala)
        print(f" {servicio_sala.describir()}")
        log_info(f"Servicio creado: {servicio_sala.describir()}")
    except Exception as e:
        print(f" Error: {e}")
        log_error("Error al crear servicio de sala", e)
    
    try:
        servicio_equipo = AlquilerEquipos("E001", "Laptop Dell", 30.00, "Computador")
        servicios.append(servicio_equipo)
        print(f" {servicio_equipo.describir()}")
        log_info(f"Servicio creado: {servicio_equipo.describir()}")
    except Exception as e:
        print(f" Error: {e}")
        log_error("Error al crear servicio de equipo", e)
    
    try:
        servicio_asesoria = AsesoriaEspecializada("A001", "Python Avanzado", 80.00, "Avanzado")
        servicios.append(servicio_asesoria)
        print(f" {servicio_asesoria.describir()}")
        log_info(f"Servicio creado: {servicio_asesoria.describir()}")
    except Exception as e:
        print(f" Error: {e}")
        log_error("Error al crear servicio de asesoría", e)
    
    # Servicio inválido (precio negativo)
    try:
        servicio_invalido = ReservaSalas("S002", "Sala Invalida", -10.00, 5)
        print(f" Servicio inválido creado por error")
    except ValueError as e:
        print(f" Error al crear servicio: {e}")
        log_error("Error al crear servicio con precio negativo", e)
    
    print(f"\nTotal servicios disponibles: {len(servicios)}")
    
    # ---- 3. CREACIÓN DE RESERVAS ----
    if clientes and servicios:
        print("\n CREACIÓN DE RESERVAS")
        print("-" * 40)
        
        # Reserva 1: Sala por 3 horas
        try:
            reserva1 = Reserva(clientes[0], servicios[0], 3)
            costo1 = reserva1.calcular_costo()
            reserva1.confirmar()
            reservas.append(reserva1)
            clientes[0].agregar_reserva(reserva1.id_reserva)
            print(f" {reserva1} - Costo: ${costo1:.2f}")
            log_info(f"Reserva creada: {reserva1.id_reserva} - Costo: ${costo1:.2f}")
        except Exception as e:
            print(f" Error: {e}")
            log_error("Error al crear reserva 1", e)
        
        # Reserva 2: Equipo por 5 días con impuesto
        try:
            reserva2 = Reserva(clientes[1], servicios[1], 5)
            costo2 = reserva2.calcular_costo(impuesto=0.25)
            reserva2.confirmar()
            reservas.append(reserva2)
            clientes[1].agregar_reserva(reserva2.id_reserva)
            print(f" {reserva2} - Costo: ${costo2:.2f} (con 25% IVA)")
            log_info(f"Reserva creada: {reserva2.id_reserva} - Costo: ${costo2:.2f}")
        except Exception as e:
            print(f" Error: {e}")
            log_error("Error al crear reserva 2", e)
        
        # Reserva 3: Asesoría por 2 horas con descuento
        try:
            reserva3 = Reserva(clientes[0], servicios[2], 2)
            costo3 = reserva3.calcular_costo(descuento=0.10)
            reserva3.confirmar()
            reservas.append(reserva3)
            clientes[0].agregar_reserva(reserva3.id_reserva)
            print(f" {reserva3} - Costo: ${costo3:.2f} (10% descuento)")
            log_info(f"Reserva creada: {reserva3.id_reserva} - Costo: ${costo3:.2f}")
        except Exception as e:
            print(f" Error: {e}")
            log_error("Error al crear reserva 3", e)
        
        # Reserva 4: Error - servicio no disponible
        try:
            servicios[1].disponible = False
            reserva4 = Reserva(clientes[0], servicios[1], 2)
            costo4 = reserva4.calcular_costo()
            print(f" Reserva creada por error: {reserva4}")
        except ServicioNoDisponible as e:
            print(f" Error esperado: {e}")
            log_error("Error al crear reserva con servicio no disponible", e)
        finally:
            servicios[1].disponible = True
        
        # Reserva 5: Error - duración inválida
        try:
            reserva5 = Reserva(clientes[0], servicios[0], 0)
            costo5 = reserva5.calcular_costo()
            print(f" Reserva creada por error: {reserva5}")
        except FechaInvalida as e:
            print(f" Error esperado: {e}")
            log_error("Error al crear reserva con duración inválida", e)
        
        print(f"\nTotal reservas creadas: {len(reservas)}")
    
    # ---- 4. OPERACIONES SOBRE RESERVAS ----
    if reservas:
        print("\n OPERACIONES SOBRE RESERVAS")
        print("-" * 40)
        
        for i, reserva in enumerate(reservas):
            try:
                if i % 2 == 0:
                    reserva.cancelar()
                    print(f" Reserva {reserva.id_reserva} cancelada")
                    log_info(f"Reserva {reserva.id_reserva} cancelada")
                else:
                    reserva.completar()
                    print(f" Reserva {reserva.id_reserva} completada")
                    log_info(f"Reserva {reserva.id_reserva} completada")
            except ErrorReserva as e:
                print(f" Error al operar sobre reserva {reserva.id_reserva}: {e}")
                log_error(f"Error al operar sobre reserva {reserva.id_reserva}", e)
    
    # ---- 5. RESUMEN FINAL ----
    print("\n RESUMEN FINAL")
    print("=" * 60)
    print(f"Total clientes registrados: {len(clientes)}")
    print(f"Total servicios disponibles: {len(servicios)}")
    print(f"Total reservas creadas: {len(reservas)}")
    
    print("\n Detalle de clientes:")
    for cliente in clientes:
        print(f"  • {cliente.nombre}: {len(cliente.historial_reservas)} reservas")
    
    print("\n Detalle de reservas:")
    for reserva in reservas:
        print(f"  • {reserva}")
    
    log_info("=== FIN DE PRUEBAS ===")
    print("\n Pruebas completadas. Revisa 'logs/sistema.log' para más detalles.")

# ---- PUNTO DE ENTRADA ----
if __name__ == "__main__":
    try:
        probar_sistema()
    except Exception as e:
        log_error("Error crítico en la aplicación", e)
        print(f"\n Error crítico: {e}")
    finally:
        print("\n Aplicación finalizada.")
        