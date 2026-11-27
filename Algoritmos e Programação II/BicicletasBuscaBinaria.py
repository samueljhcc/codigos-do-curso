# Cada cadastro é uma lista: código, modelo e aro.
# A lista de cadastros já está ordenada pelo código da bicicleta.
cadastros = [
    [101, 'Caloi Explorer', 29],
    [205, 'Show Nextep', 29],
    [310, 'Colli GPS', 26],
    [425, 'KSW XLT100', 29],
    [530, 'GTA Rebel', 26],
    [640, 'GTS M1', 29],
    [755, 'Totem Blitz', 26]
]


# FUNÇÃO 1: Busca Binária
# Procura o código na lista ordenada.
# Devolve (True, posição) se encontrou ou (False, posição onde deveria ficar).
def busca_binaria(lista, codigo):
    l = 0
    r = len(lista) - 1

    # Loop condicional para a busca binária.
    while l <= r:

        m = int((l+r) / 2)

        # Compara o código do meio da lista com o código buscado.
        if lista[m][0] > codigo:
            r = m - 1
        elif lista[m][0] < codigo:
            l = m + 1
        else:
            return True, m

    # Se não achou, "l" é a posição certa para inserir mantendo a ordem.
    return False, l


# FUNÇÃO 2: Buscar
# Pede um código ao usuário e mostra o cadastro, se existir.
def buscar(lista):
    print('\n--- BUSCAR BICICLETA ---')
    codigo = int(input('Digite o código que deseja buscar: '))

    achou, posicao = busca_binaria(lista, codigo)

    if achou:
        print('O código {} foi encontrado na posição {} da lista.'.format(codigo, posicao))
        print('Modelo: {} | Aro: {}'.format(lista[posicao][1], lista[posicao][2]))
    else:
        print('O código {} não foi encontrado na lista!'.format(codigo))


# FUNÇÃO 3: Adicionar
# Adiciona um novo cadastro mantendo a lista ordenada pelo código.
def adicionar(lista):
    print('\n--- ADICIONAR BICICLETA ---')
    codigo = int(input('Digite o código da nova bicicleta: '))

    achou, posicao = busca_binaria(lista, codigo)

    if achou:
        print('Já existe uma bicicleta com o código {}!'.format(codigo))
    else:
        modelo = input('Digite o modelo: ')
        aro = int(input('Digite o aro: '))

        # Insere na posição encontrada pela busca binária.
        lista.insert(posicao, [codigo, modelo, aro])
        print('Cadastro inserido na posição {} da lista.'.format(posicao))


# FUNÇÃO 4: Mostrar
# Mostra todos os cadastros da lista.
def mostrar(lista):
    print('\n--- BICICLETAS CADASTRADAS ---')
    for item in lista:
        print('Código: {} | Modelo: {} | Aro: {}'.format(item[0], item[1], item[2]))


# PROGRAMA PRINCIPAL
opcao = ''

while opcao != '4':
    print('\n===== MENU - BICICLETAS =====')
    print('1 - Buscar cadastro')
    print('2 - Adicionar cadastro')
    print('3 - Mostrar lista')
    print('4 - Sair')
    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        buscar(cadastros)
    elif opcao == '2':
        adicionar(cadastros)
    elif opcao == '3':
        mostrar(cadastros)
    elif opcao == '4':
        print('Até logo!')
    else:
        print('Opção inválida! Tente de novo.')