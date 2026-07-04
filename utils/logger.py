# utils/logger.py
import logging
import os

# Creamos la carpeta logs si no existe
if not os.path.exists("logs"):
    os.makedirs("logs")

# Configuramos cómo se guardarán los logs
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/sistema.log", encoding='utf-8'),
        logging.StreamHandler()
    ]
)

def log_info(mensaje):
    logging.info(mensaje)

def log_error(mensaje, error=None):
    if error:
        logging.error(f"{mensaje} - Error: {str(error)}")
    else:
        logging.error(mensaje)

def log_warning(mensaje):
    logging.warning(mensaje)
    