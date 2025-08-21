class Carro:
    def __init__(self, modelo, cor, ano):
        self.modelo = modelo
        self.cor = cor
        self.ano = ano

    def exibir_info(self):
        return f"{self.modelo} - {self.cor} - {self.ano}"

    def editar(self, modelo=None, cor=None, ano=None):
        if modelo:
            self.modelo = modelo
        if cor:
            self.cor = cor
        if ano:
            self.ano = ano
