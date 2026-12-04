# Dados iniciais para o Bubble Sort.
lista = [5, 3, 8, 1, 4]
n = len(lista)

print('Lista antes de ordenar:', lista)

# Loop das passadas.
for i in range(n - 1):

    # Compara os vizinhos e troca se estiverem fora de ordem.
    for j in range(n - 1 - i):
        if lista[j] > lista[j + 1]:
            aux = lista[j]
            lista[j] = lista[j + 1]
            lista[j + 1] = aux

    print('Passada {}: {}'.format(i + 1, lista))

print('Lista depois de ordenar:', lista)