from enums.tipo_pedido import TipoPedido

class FilaPedidos:
    _instance = None  # Armazena a única instância da classe
    
    def __new__(cls):
        """Método especial que controla a criação de novas instâncias"""
        if cls._instance is None:
            # Se não existe instância, cria uma nova
            cls._instance = super().__new__(cls)
            cls._instance.fila = []  # Fila para pedidos normais
            cls._instance.expressos = []  # Fila prioritária para pedidos expressos
        return cls._instance
    
    def adicionar_pedido(self, pedido):
        """Adiciona um pedido à fila apropriada (normal ou expressa)"""
        if pedido.tipo == TipoPedido.DELIVERY_EXPRESSO:
            self.expressos.append(pedido)
            print(f"Pedido expresso {pedido.id} adicionado à fila prioritária")
        else:
            self.fila.append(pedido)
            print(f"Pedido {pedido.id} adicionado à fila normal")
    
    def processar_proximo(self):
        """Remove e retorna o próximo pedido a ser processado (expressos têm prioridade)"""
        if self.expressos:
            return self.expressos.pop(0)
        elif self.fila:
            return self.fila.pop(0)
        return None