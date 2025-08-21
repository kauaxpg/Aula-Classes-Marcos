from classes.garagem import adicionar_carro, editar_carro, excluir_carro, listar_carros

def menu():
    while True:
        print("\n=== MENU GARAGEM ===")
        print("1 - Adicionar carro")
        print("2 - Editar carro")
        print("3 - Excluir carro")
        print("4 - Listar carros")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            modelo = input("Modelo: ")
            cor = input("Cor: ")
            ano = input("Ano: ")
            adicionar_carro(modelo, cor, ano)

        elif opcao == "2":
            listar_carros()
            indice = int(input("Digite o índice do carro a editar: "))
            modelo = input("Novo modelo (ou Enter p/ manter): ") or None
            cor = input("Nova cor (ou Enter p/ manter): ") or None
            ano = input("Novo ano (ou Enter p/ manter): ") or None
            editar_carro(indice, modelo, cor, ano)

        elif opcao == "3":
            listar_carros()
            indice = int(input("Digite o índice do carro a excluir: "))
            excluir_carro(indice)

        elif opcao == "4":
            listar_carros()

        elif opcao == "0":
            print("Saindo.")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()
