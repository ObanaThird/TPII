from clientes import Cliente
from pedidos import Pedido

cliente = Cliente("Maria", "email@dominio.com", "001")

cliente.falar_oi()
cliente.falar_tchau()

pedido = Pedido("03", 9.90, "2025180")
pedido.atualizar_pedido("Pedido Em Transporte")
print(vars(pedido))