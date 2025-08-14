class Pedido:
    def __init__(self, numero, valor, cod_cli):
        self._numero = numero
        self._valor = valor
        self._status = "Pedido Criado"
        self._cod_cli = cod_cli
        
    def atualizar_pedido(self, status):
        self._status = status
        