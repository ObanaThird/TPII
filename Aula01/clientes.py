class Cliente:
    def __init__(self, nome, email, cod_cli):
        self._nome = nome
        self._email = email
        self._cod_cli = cod_cli

    def falar_oi(self):
        mensagem = f"Olá {self._nome}, seja bem vindo(a)!"
        return print(mensagem)
    
    def falar_tchau(self):
        mensagem = f"Até logo {self._nome}!"
        return print(mensagem)