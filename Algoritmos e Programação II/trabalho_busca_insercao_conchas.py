# Trabalho - Busca e Inserção (27/11)
# Sistema de cadastro de conchas usando BUSCA BINÁRIA e INSERÇÃO EM ORDEM

# Lista que armazena as conchas
# Cada concha é uma lista com 3 informações: [id, cor, quantidade]
# Exemplo: [5, "branca", 10]
conchas = []


# Função 1: busca binária
# Procura o id na lista (que está sempre ordenada pelo id)
# - Se encontrar, retorna a posição onde o id está
# - Se não encontrar, retorna a posição onde o id DEVERIA ficar
def buscaBin(conchas, id):
    inicio = 0
    fim = len(conchas) - 1

    # Enquanto ainda existir um pedaço da lista para procurar
    while inicio <= fim:
        # Pega a posição do meio
        meio = (inicio + fim) // 2

        # conchas[meio][0] é o id da concha do meio
        if conchas[meio][0] == id:
            return meio              # achou o id
        elif conchas[meio][0] < id:
            inicio = meio + 1        # o id está na metade da direita
        else:
            fim = meio - 1           # o id está na metade da esquerda

    # Não achou: "inicio" é a posição certa para inserir
    return inicio


# Função 2: inserir uma concha na posição certa (mantendo a ordem)
def inserir(id, cor, qtd, conchas):
    # Usa a busca binária para descobrir a posição
    pos = buscaBin(conchas, id)

    # Se já existe uma concha com esse id, não cadastra de novo
    if pos < len(conchas) and conchas[pos][0] == id:
        print("Já existe uma concha com esse ID!")
    else:
        # Insere a nova concha na posição encontrada
        conchas.insert(pos, [id, cor, qtd])
        print("Concha cadastrada com sucesso!")


# Função 3: cadastrar (recebe os dados do usuário)
def cadastrar():
    print("\n--- CADASTRAR CONCHA ---")

    id = int(input("Digite o ID: "))
    cor = input("Digite a cor: ")
    qtd = int(input("Digite a quantidade: "))

    inserir(id, cor, qtd, conchas)


# Função 4: listar todas as conchas
def listar():
    print("\n--- LISTA DE CONCHAS ---")

    if len(conchas) == 0:
        print("Nenhuma concha cadastrada.")
    else:
        # Percorre a lista (que já está em ordem de id)
        for concha in conchas:
            print("ID:", concha[0], "| Cor:", concha[1], "| Quantidade:", concha[2])


# Função 5: buscar uma concha pelo id
def buscar():
    print("\n--- BUSCAR CONCHA ---")

    id = int(input("Digite o ID que deseja buscar: "))

    # Usa a busca binária
    pos = buscaBin(conchas, id)

    # Confere se a posição existe e se o id é o mesmo
    if pos < len(conchas) and conchas[pos][0] == id:
        print("Concha encontrada na posição", pos)
        print("ID:", conchas[pos][0], "| Cor:", conchas[pos][1], "| Quantidade:", conchas[pos][2])
    else:
        print("Concha não encontrada.")


# Menu principal utilizando While
opcao = -1
while opcao != 0:
    print("\n===== MENU CONCHAS =====")
    print("1 - Cadastrar concha")
    print("2 - Listar conchas")
    print("3 - Buscar concha")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        cadastrar()
    elif opcao == 2:
        listar()
    elif opcao == 3:
        buscar()
    elif opcao == 0:
        print("Programa encerrado!")
    else:
        print("Opção inválida!")
