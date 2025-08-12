class Pessoa:
    """Classe base para pessoas no sistema"""
    def __init__(self, nome: str, cpf: str, email: str):
        self.nome = nome
        self.cpf = cpf
        self.email = email

class Cliente(Pessoa):
    """Classe que representa um cliente do sistema"""
    def __init__(self, nome: str, cpf: str, email: str):
        super().__init__(nome, cpf, email)
        self.pedidos = []  # Lista de pedidos feitos pelo cliente

class Entregador(Pessoa):
    """Classe que representa um entregador do sistema"""
    def __init__(self, nome: str, cpf: str, email: str):
        super().__init__(nome, cpf, email)
        self.disponivel = True  # Status de disponibilidade
    
    def aceitar_pedido(self, pedido):
        """Tenta aceitar um pedido para entrega"""
        if self.disponivel:
            self.disponivel = False
            pedido.entregador = self
            pedido.status = "Em transporte"
            return True
        return False
    
    def finalizar_entrega(self):
        """Marca o entregador como disponível novamente"""
        self.disponivel = True