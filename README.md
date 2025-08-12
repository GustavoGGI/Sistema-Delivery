# Sistema de Delivery

Um sistema de delivery completo implementado em Python, utilizando vários padrões de projeto.

## Funcionalidades

- Cadastro de restaurantes, clientes e entregadores
- Sistema de pedidos com diferentes tipos (retirada, delivery comum, expresso)
- Fila de pedidos com prioridade para pedidos expressos
- Sistema de notificação (email/SMS)
- Interface de menu no console

## Padrões de Projeto Utilizados

- **Singleton**: Para a fila de pedidos e sistema principal
- **Factory**: Para criação de diferentes tipos de pedidos
- **Strategy**: Para o sistema de notificação
- **Dependency Inversion**: Para o sistema de notificação

## Como Executar

1. Clone o repositório
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute o sistema: `python src/main.py`

## Estrutura do Projeto
