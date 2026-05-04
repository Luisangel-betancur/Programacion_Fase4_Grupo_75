import logging
from abc import ABC, abstractmethod

# 1. CONFIGURACIÓN DE LOGS (Requisito: Registro de todos los errores)
logging.basicConfig(
    filename='sistema_errores.log', 
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. EXCEPCIONES PERSONALIZADAS (Requisito: Robustez del sistema)
class ErrorValidacionDatos(Exception):
    """Excepción para errores en datos de entrada del cliente."""
    pass

# 3. CLASE ABSTRACTA GENERAL (Requisito: Arquitectura OO)[cite: 2]
class EntidadBase(ABC):
    @abstractmethod
    def obtener_informacion(self):
        pass

# 4. CLASE CLIENTE (Requisito: Encapsulación y Validaciones Robustas)[cite: 2]
class Cliente(EntidadBase):
    def __init__(self, id_cliente, nombre, correo):
        # Atributos privados (Encapsulación)[cite: 2]
        self.__id_cliente = id_cliente
        self.__nombre = nombre
        self.__correo = correo
        self.validar_cliente()

    def validar_cliente(self):
        """Implementa validaciones estrictas[cite: 2]"""
        try:
            if not self.__nombre or len(self.__nombre) < 3:
                raise ErrorValidacionDatos("Nombre de cliente muy corto o inválido.")
            if "@" not in self.__correo:
                raise ErrorValidacionDatos(f"Formato de correo incorrecto: {self.__correo}")
        except ErrorValidacionDatos as e:
            logging.error(f"Error al validar cliente: {e}")
            raise

    def obtener_informacion(self):
        return f"ID: {self.__id_cliente} | Nombre: {self.__nombre} | Correo: {self.__correo}"

# --- ESPACIO PARA COMPAÑEROS ---
# Aquí los compañeros deben heredar de la clase abstracta 'Servicio' 
# y desarrollar las clases 'Reserva' según el Anexo 3.

# 5. SIMULACIÓN INICIAL (Requisito: Operaciones de prueba)[cite: 2]
if __name__ == "__main__":
    print("--- Sistema de Gestión Software FJ (Iniciando) ---")
    try:
        # Prueba de registro exitoso
        user1 = Cliente(101, "Luisangel Betancur", "luis@ejemplo.com")
        print(f"Registro exitoso: {user1.obtener_informacion()}")
        
        # Prueba de error controlado (esto generará un log)
        user2 = Cliente(102, "L", "correo-sin-arroba")
    except Exception as e:
        print(f"Operación fallida controlada: {e}")
        print("El error ha sido registrado en 'sistema_errores.log'.")