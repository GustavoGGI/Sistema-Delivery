from enum import Enum


class TipoPedido(Enum):
    """Enum que define os tipos de pedidos disponíveis"""
    RETIRADA = 1          # Cliente retira no restaurante
    DELIVERY_COMUM = 2    # Entrega padrão
    DELIVERY_EXPRESSO = 3 # Entrega rápida com taxa adicional