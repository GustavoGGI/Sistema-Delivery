from abc import ABC, abstractmethod
from typing import List, Dict
from enums.tipo_pedido import TipoPedido

class Pedido(ABC):
    def __init__(self, id: int, itens: List[Dict], cliente, restaurante):
        """Inicializa um pedido com dados básicos"""
        self.id = id
        self.itens = itens          # Lista de itens do pedido
        self.cliente = cliente      # Cliente que fez o pedido
        self.restaurante = restaurante  # Restaurante do pedido
        self.status = "Recebido"   # Status inicial do pedido
        self.entregador = None     # Entregador atribuído (se houver)
    
    @abstractmethod
    def calcular_total(self):
        """Método abstrato que deve ser implementado por cada tipo de pedido"""
        pass

# Implementação concreta para pedidos de retirada no local
class PedidoRetirada(Pedido):
    def __init__(self, id: int, itens: List[Dict], cliente, restaurante):
        super().__init__(id, itens, cliente, restaurante)
        self.tipo = TipoPedido.RETIRADA
    
    def calcular_total(self):
        """Calcula o total sem taxa de entrega"""
        total = sum(item['preco'] * item['quantidade'] for item in self.itens)
        return total

# Implementação concreta para pedidos de entrega comum
class PedidoDeliveryComum(Pedido):
    def __init__(self, id: int, itens: List[Dict], cliente, restaurante):
        super().__init__(id, itens, cliente, restaurante)
        self.tipo = TipoPedido.DELIVERY_COMUM
        self.taxa_delivery = 5.00
    
    def calcular_total(self):
        """Calcula o total com taxa de entrega fixa"""
        subtotal = sum(item['preco'] * item['quantidade'] for item in self.itens)
        return subtotal + self.taxa_delivery # Taxa de entrega fixa

# Implementação concreta para pedidos de entrega expressa
class PedidoDeliveryExpresso(Pedido):
    def __init__(self, id: int, itens: List[Dict], cliente, restaurante):
        super().__init__(id, itens, cliente, restaurante)
        self.tipo = TipoPedido.DELIVERY_EXPRESSO
        self.taxa_delivery = 10.00  # Taxa adicional para entrega expressa
    
    def calcular_total(self):
        """Calcula o total com taxa fixa + taxa expressa"""
        subtotal = sum(item['preco'] * item['quantidade'] for item in self.itens)
        return subtotal + self.taxa_delivery

# Fábrica que cria os pedidos baseado no tipo
class PedidoFactory:
    @staticmethod
    def criar_pedido(tipo: TipoPedido, id: int, itens: List[Dict], cliente, restaurante):
        """Método estático que cria o pedido apropriado baseado no tipo"""
        if tipo == TipoPedido.RETIRADA:
            return PedidoRetirada(id, itens, cliente, restaurante)
        elif tipo == TipoPedido.DELIVERY_COMUM:
            return PedidoDeliveryComum(id, itens, cliente, restaurante)
        elif tipo == TipoPedido.DELIVERY_EXPRESSO:
            return PedidoDeliveryExpresso(id, itens, cliente, restaurante)
        else:
            raise ValueError("Tipo de pedido inválido")
