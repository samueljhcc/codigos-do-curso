# Valores iniciais para a ordenação Bubble Sort.
lista = [5, 3, 8, 1, 4]
n = len(lista)

# Estrutura de repetição para ordenar a lista.
for i in range(n - 1):

    for j in range(n - 1 - i):
        if lista[j] > lista[j + 1]: # Número atual sendo maior que o seguinte.
            aux = lista[j] # Função auxiliar para armazenar o número atual.
            lista[j] = lista[j + 1] # Número atual receber (troca) o número seguinte
            lista[j + 1] = aux # Segue a repetição até que todos os números estejam ordenados.

print(lista)