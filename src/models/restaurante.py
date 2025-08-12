class Prato:
    """Classe que representa um item do cardápio"""
    def __init__(self, nome: str, categoria: str, preco: float):
        self.nome = nome
        self.categoria = categoria
        self.preco = preco

class Restaurante:
    """Classe que representa um restaurante no sistema"""
    def __init__(self, nome: str):
        self.nome = nome
        self.cardapio = []  # Lista de pratos oferecidos
    
    def adicionar_prato(self, prato: Prato):
        """Adiciona um prato ao cardápio"""
        self.cardapio.append(prato)
    
    def mostrar_cardapio(self):
        """Exibe o cardápio do restaurante"""
        print(f"\nCardápio do {self.nome}:")
        for i, prato in enumerate(self.cardapio, 1):
            print(f"{i}. {prato.nome} - R${prato.preco:.2f} ({prato.categoria})")
