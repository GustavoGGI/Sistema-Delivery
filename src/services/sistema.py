from models.fila_pedidos import FilaPedidos
from services.notificacao import Notificador, NotificadorEmail, NotificadorSMS
from models.restaurante import Prato, Restaurante
from models.pessoa import Pessoa, Cliente, Entregador
from enums.tipo_pedido import TipoPedido
from models.pedido import Pedido, PedidoDeliveryComum, PedidoDeliveryExpresso, PedidoRetirada, PedidoFactory
from typing import List, Dict

class SistemaDelivery:
    _instance = None  # Armazena a única instância do sistema
    
    def __new__(cls):
        """Garante que só exista uma instância do sistema"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # Inicializa as listas de dados
            cls._instance.restaurantes = []
            cls._instance.clientes = []
            cls._instance.entregadores = []
            cls._instance.fila_pedidos = FilaPedidos()  # Usa o Singleton da fila
            cls._instance.notificador = NotificadorEmail()  # Notificador padrão
            cls._instance.ultimo_id_pedido = 0  # Contador para IDs de pedidos
        return cls._instance
    
    def set_notificador(self, notificador: Notificador):
        """Altera o método de notificação (inversão de dependência)"""
        self.notificador = notificador
    
    def cadastrar_restaurante(self, restaurante: Restaurante):
        """Adiciona um restaurante ao sistema"""
        self.restaurantes.append(restaurante)
    
    def cadastrar_cliente(self, cliente: Cliente):
        """Adiciona um cliente ao sistema"""
        self.clientes.append(cliente)
    
    def cadastrar_entregador(self, entregador: Entregador):
        """Adiciona um entregador ao sistema"""
        self.entregadores.append(entregador)
    
    def fazer_pedido(self, tipo: TipoPedido, itens: List[Dict], cliente: Cliente, restaurante: Restaurante):
        self.ultimo_id_pedido += 1
        pedido = PedidoFactory.criar_pedido(tipo, self.ultimo_id_pedido, itens, cliente, restaurante)
        cliente.pedidos.append(pedido)

        if tipo == TipoPedido.RETIRADA:
            mensagem = f"Pedido #{pedido.id} pronto para retirada. Total: R${pedido.calcular_total():.2f}"
            self.notificador.enviar(cliente.email, mensagem)
            print(f"Pedido #{pedido.id} (Retirada) confirmado. Aguardando no balcão!")
        else:
            self.fila_pedidos.adicionar_pedido(pedido)  # Só adiciona à fila se NÃO for retirada
            mensagem = f"Pedido #{pedido.id} recebido. Total: R${pedido.calcular_total():.2f}"
            self.notificador.enviar(cliente.email, mensagem)
        
        return pedido
    
    def atribuir_entregador(self):
        """Tenta atribuir um entregador ao próximo pedido na fila"""
        pedido = self.fila_pedidos.processar_proximo()
        if pedido:
            for entregador in self.entregadores:
                if entregador.aceitar_pedido(pedido):
                    # Notifica o cliente sobre o entregador
                    mensagem = f"Pedido #{pedido.id} com valor ${pedido.calcular_total()} está a caminho com {entregador.nome}"
                    self.notificador.enviar(pedido.cliente.email, mensagem)
                    return True
        return False