# Exercício 7
# Uma central de atendimento telefônico gerencia chamadas em espera usando
# uma pilha. Isso significa que a última chamada recebida será a primeira a ser
# atendida.
# • Crie uma pilha vazia para armazenar as chamadas em espera.
# • Empilhe três chamadas com identificadores numéricos.
# • Mostre qual chamada será atendida primeiro.
# • Atenda a última chamada recebida e mostre a nova chamada no topo da
# pilha.
# • Verifique se ainda há chamadas na pilha após os atendimentos.

pilha = []

pilha.append(101)
pilha.append(102)
pilha.append(103)

print("Próxima chamada a ser atendida:", pilha[-1])

if len(pilha) > 0:
    atendida = pilha.pop()
    print("Atendendo chamada:", atendida)

if len(pilha) > 0:
    print("Nova chamada no topo:", pilha[-1])
else:
    print("Pilha vazia")

if len(pilha) == 0:
    print("Não há chamadas na pilha")
else:
    print("Ainda há chamadas na pilha")