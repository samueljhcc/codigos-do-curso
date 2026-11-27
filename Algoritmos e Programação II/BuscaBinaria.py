# Dados inicias para a busca binária.
numero = int(input('Digite o número que deseja buscar: '))
lista = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
l = 0
r = len(lista) - 1

# Loop condicional para a busca binária.
while l <= r:

    m = int((l+r) / 2)

    # Manipulações de ordem do meio da lista para encontrar o número desejado.
    if lista[m] > numero:
        r = m - 1
    elif lista[m] < numero:
        l = m + 1
    else:
        print('O número {} foi encontrado na posição {} da lista.'.format(numero, m))
        break
else:
    print('O número {} não foi encontrado na lista!'.format(numero))