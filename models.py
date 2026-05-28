from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Orden:
    descripcion: str
    estado: str = "Pendiente"
    id: Optional[int] = None
    fecha: str = field(default_factory=lambda: datetime.now().isoformat())

class ColaOrdenes:
    def __init__(self, db):   
        self.db = db

    def agregar(self, descripcion: str):
        """Agrega una nueva orden a la base de datos"""
        self.db.agregar_orden(descripcion)

    def procesar_siguiente(self):
        """Procesa la orden más antigua (FIFO - Cola)"""
        pendientes = self.db.obtener_pendientes()
        if pendientes.empty:
            return False, "No hay órdenes pendientes"
        
        orden_id = int(pendientes.iloc[0]['id'])
        orden_desc = pendientes.iloc[0]['orden']
        
        self.db.procesar_orden(orden_id)
        return True, f" Procesada: {orden_desc}"