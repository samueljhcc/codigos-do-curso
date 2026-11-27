# FUNÇÃO 1: ferramentas
# Mostra as ferramentas da caixa e permite adicionar uma nova.
# Recebe a lista "caixa" como parâmetro.
def ferramentas(caixa):
    print("\n--- FERRAMENTAS ---")
    print("Ferramentas na caixa:")

    # Percorre a lista e imprime cada ferramenta
    for item in caixa:
        print("-", item)

    # Entrada de dados: usuário digita a nova ferramenta
    nova = input("Digite uma ferramenta para adicionar: ")

    # Modifica os dados: adiciona a ferramenta no final da lista
    caixa.append(nova)

    print("Caixa atualizada:", caixa)

# FUNÇÃO 2: cuidados
# Diz se a corrente precisa ser lubrificada.
def cuidados():
    print("\n--- CUIDADOS ---")

    # Entrada de dados: converte para número inteiro com int()
    dias = int(input("Há quantos dias lubrificou a corrente? "))
    chuva = input("Pedalou na chuva? (s/n): ")

    # Decisão: 30 dias ou mais, OU pedalou na chuva
    if dias >= 30 or chuva == "s":
        print("Lubrifique a corrente!")
    else:
        print("Corrente em dia.")

    lubrificou = input("Lubrificou agora? (s/n): ")

    # Modifica os dados: zera o contador de dias
    if lubrificou == "s":
        dias = 0
        print("Contador de dias zerado:", dias)

# FUNÇÃO 3: revisao
# Calcula quantos km a bike rodou desde a última revisão.
# Recebe o km da última revisão e DEVOLVE o km atualizado.
def revisao(km_ultima):
    print("\n--- REVISÃO ---")

    km_atual = int(input("Quantos km tem a bicicleta agora? "))

    # Cálculo: quanto rodou desde a última revisão
    rodou = km_atual - km_ultima

    # Revisão a cada 1000 km
    if rodou >= 1000:
        print("Hora de revisar a bicicleta!")
    else:
        print("Faltam", 1000 - rodou, "km para a próxima revisão.")

    fez = input("Fez a revisão agora? (s/n): ")

    # Modifica os dados: a última revisão passa a ser o km atual
    if fez == "s":
        km_ultima = km_atual
        print("Revisão registrada em", km_ultima, "km.")

    # Devolve o valor (atualizado ou não) para o programa principal
    return km_ultima

# PROGRAMA PRINCIPAL

# Dados iniciais do programa
caixa = ["chave Allen", "bomba de ar", "chave de roda"]
km_ultima = 0
opcao = ""

# Laço WHILE: repete o menu até o usuário digitar 4
while opcao != "4":
    print("\n===== MENU - BICICLETAS =====")
    print("1 - Ferramentas")
    print("2 - Cuidados")
    print("3 - Revisão")
    print("4 - Sair")
    opcao = input("Escolha uma opção: ")

    # Chama a função de acordo com a opção escolhida
    if opcao == "1":
        ferramentas(caixa)
    elif opcao == "2":
        cuidados()
    elif opcao == "3":
        # Guarda o valor devolvido pela função
        km_ultima = revisao(km_ultima)
    elif opcao == "4":
        print("Até logo!")
    else:
        print("Opção inválida! Tente de novo.")