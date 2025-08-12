from models.fila_pedidos import FilaPedidos
from services.notificacao import Notificador, NotificadorEmail, NotificadorSMS
from models.restaurante import Prato, Restaurante
from models.pessoa import Pessoa, Cliente, Entregador
from enums.tipo_pedido import TipoPedido
from models.pedido import Pedido, PedidoDeliveryComum, PedidoDeliveryExpresso, PedidoRetirada, PedidoFactory
from typing import List, Dict
from services.sistema import SistemaDelivery

def menu_principal():
    """Função principal que exibe o menu e gerencia a interação"""
    sistema = SistemaDelivery()
    
    # Cadastro inicial de dados de exemplo (apenas na primeira execução)
    if not sistema.restaurantes:
        # Cria um restaurante com alguns pratos
        restaurante1 = Restaurante("Pizzaria do Zé")
        restaurante1.adicionar_prato(Prato("Pizza Margherita", "Pizza", 45.90))
        restaurante1.adicionar_prato(Prato("Pizza Calabresa", "Pizza", 49.90))
        restaurante1.adicionar_prato(Prato("Refrigerante", "Bebida", 8.50))
        sistema.cadastrar_restaurante(restaurante1)

        restaurante2 = Restaurante("Pastelaria Preferida")
        restaurante2.adicionar_prato(Prato("Pastei de Queijo", "Pasteis", 9.50))
        sistema.cadastrar_restaurante(restaurante2)

        # Cria um cliente de exemplo
        cliente1 = Cliente("João Silva", "123.456.789-00", "joao@email.com")
        sistema.cadastrar_cliente(cliente1)
        
        # Cria um entregador de exemplo
        entregador1 = Entregador("Carlos Motoboy", "987.654.321-00", "carlos@entregas.com")
        sistema.cadastrar_entregador(entregador1)
    
    # Loop principal do menu
    while True:
        print("\n=== Sistema de Delivery ===")
        print("1. Ver cardápio dos restaurantes")
        print("2. Fazer pedido")
        print("3. Atribuir entregador a pedido")
        print("4. Trocar método de notificação (Email/SMS)")
        print("5. Finalizar Entrega")
        print("6. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            # Mostra o cardápio de todos os restaurantes
            for restaurante in sistema.restaurantes:
                restaurante.mostrar_cardapio()
                print("\n")
        
        elif opcao == "2":
            # Verifica se há clientes e restaurantes cadastrados
            if not sistema.clientes or not sistema.restaurantes:
                print("Cadastre clientes e restaurantes primeiro!")
                continue
            
            print("\nSelecione o cliente cadastrado: ")
            for i, cliente in enumerate(sistema.clientes, 1):
                print(i, ". ", cliente.nome)
            idx = int(input("Selecione o cliente: ")) - 1
            cliente = sistema.clientes[idx]

            print("\nSelecione um restaurante cadastrado: ")
            for i, restaurante in enumerate(sistema.restaurantes, 1):
                print(i, ". ", restaurante.nome)
            idx = int(input("Selecione o restaurante: ")) - 1
            restaurante = sistema.restaurantes[idx]
            
            # Mostra cardápio e coleta itens do pedido
            restaurante.mostrar_cardapio()
            itens = []
            while True:
                item_idx = input("Digite o número do item (ou 0 para finalizar): ")
                if item_idx == "0":
                    break
                try:
                    prato = restaurante.cardapio[int(item_idx)-1]
                    quantidade = int(input(f"Quantidade de {prato.nome}: "))
                    itens.append({
                        "nome": prato.nome,
                        "preco": prato.preco,
                        "quantidade": quantidade
                    })
                except (ValueError, IndexError):
                    print("Opção inválida!")
            
            if not itens:
                print("Nenhum item selecionado!")
                continue
            
            # Menu de tipos de pedido
            print("\nTipos de pedido:")
            print("1. Retirada no local")
            print("2. Delivery comum")
            print("3. Delivery expresso")
            tipo_opcao = input("Escolha o tipo de pedido: ")
            
            # Converte a opção para o enum correspondente
            if tipo_opcao == "1":
                tipo = TipoPedido.RETIRADA
            elif tipo_opcao == "2":
                tipo = TipoPedido.DELIVERY_COMUM
            elif tipo_opcao == "3":
                tipo = TipoPedido.DELIVERY_EXPRESSO
            else:
                print("Opção inválida!")
                continue
            
            # Cria o pedido usando o sistema
            pedido = sistema.fazer_pedido(tipo, itens, cliente, restaurante)
            print(f"Pedido #{pedido.id} criado com sucesso! Total: R${pedido.calcular_total():.2f}")
        
        elif opcao == "3":
            # Tenta atribuir um entregador
            if sistema.atribuir_entregador():
                print("Entregador atribuído com sucesso!")
            else:
                print("Nenhum pedido disponível ou entregadores indisponíveis!")
        
        elif opcao == "4":
            # Menu para trocar o método de notificação
            print("Selecione o método de notificação:")
            print("1. Email")
            print("2. SMS")
            notif_opcao = input("Opção: ")
            
            if notif_opcao == "1":
                sistema.set_notificador(NotificadorEmail())
                print("Notificação por Email ativada!")
            elif notif_opcao == "2":
                sistema.set_notificador(NotificadorSMS())
                print("Notificação por SMS ativada!")
            else:
                print("Opção inválida!")
        
        elif opcao == "5":
            entregadores_ocupados = [entregador for entregador in sistema.entregadores if not entregador.disponivel]
            if not entregadores_ocupados:
                print("Não há entregas em andamento!")
                continue  # Volta ao menu se não houver entregadores ocupados
            
            print("\nEntregadores em viagem:")
            for i, entregador in enumerate(entregadores_ocupados, 1):
                print(f"{i}. {entregador.nome}")
            
            try:
                idx = int(input("Selecione o entregador que finalizou a entrega: ")) - 1
                if 0 <= idx < len(entregadores_ocupados):
                    entregador = entregadores_ocupados[idx]
                    entregador.finalizar_entrega()
                    print(f"Entrega de {entregador.nome} finalizada!")
                else:
                    print("Índice inválido!")
            except ValueError:
                print("Digite um número válido!")
        elif opcao == "6":
            # Sai do sistema
            print("Saindo do sistema...")
            break
        
        else:
            print("Opção inválida!")

# Ponto de entrada do programa
if __name__ == "__main__":
    menu_principal()