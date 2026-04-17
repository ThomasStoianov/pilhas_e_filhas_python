# Exercício 1
# Implementar uma pilha simples utilizando uma lista.
# 1. Crie uma pilha vazia (utilizando uma lista).
# 2. Empilhe (adicione) os números 5, 10 e 15 na pilha.
# 3. Mostre o topo da pilha (último elemento).
# 4. Desempilhe (remova) o topo da pilha e mostre o novo topo.
# 5. Verifique se a pilha está vazia e imprima o resultado.

lista = []

# Adiciona os numeros
lista.append(5)
lista.append(10)
lista.append(15)

print(lista)

# Mostra o topo da pilha
ultimo_elemento = lista[-1]
print(f"O último elemento da lista é: {ultimo_elemento}")

# Mostra a lista sem o ultimo elemento
lista_removida = lista.pop()

# Ve se a lista ainda tem numeros
if (len(lista) > 0):
    print(lista)
else:
    print("Não tem mais lista")

# Se a lista esta vazia
if (len(lista) == 0):
    print("A lista está vazia")
    print(lista)
else:
    print("A lista não está vazia")

print(lista)