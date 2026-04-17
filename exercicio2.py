# Exercício 2
# Criar uma pilha e manipular seus elementos.
# 1. Crie uma pilha utilizando uma lista.
# 2. Empilhe 3 números inteiros de sua escolha.
# 3. Mostre o topo da pilha.
# 4. Desempilhe o topo e mostre o novo topo.
# 5. Tente desempilhar todos os elementos e mostrar se a pilha ficou vazia.

lista = []

lista.append(17)
lista.append(8)
lista.append(9)

topo_lista = lista[-1]
print(f"Topo da lista: {topo_lista}")

lista.pop()

# novo topo correto
if len(lista) > 0:
    print(f"Novo topo: {lista[-1]}")
else:
    print("A lista está vazia")

for n in range(len(lista)):
    lista.pop()
    print(lista)

if len(lista) == 0:
    print("A pilha está vazia")
else:
    print("A pilha não está vazia")