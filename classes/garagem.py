from .carro import Carro

carros = []

def adicionar_carro(modelo, cor, ano):
    carro = Carro(modelo, cor, ano)
    carros.append(carro)
    print(f"Carro {modelo} adicionado com sucesso")

def editar_carro(indice, modelo=None, cor=None, ano=None):
    if 0 <= indice < len(carros):
        carros[indice].editar(modelo, cor, ano)
        print("Carro editado com sucesso")
    else:
        print("Índice inválido")

def excluir_carro(indice):
    if 0 <= indice < len(carros):
        removido = carros.pop(indice)
        print(f"Carro {removido.modelo} removido com sucesso")
    else:
        print("Índice inválido!")

def listar_carros():
    if not carros:
        print("Nenhum carro cadastrado")
    else:
        for i, carro in enumerate(carros):
            print(f"{i} - {carro.exibir_info()}")
