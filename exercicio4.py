# Exercício 4
# Criar uma implementação simples de uma fila (Queue) usando listas.
# 1. Crie uma fila vazia.
# 2. Enfileire 3 números inteiros na fila.
# 3. Mostre o primeiro elemento da fila.
# 4. Desenfileire o primeiro elemento e mostre o novo primeiro elemento.
# 5. Verifique se a fila está vazia após as remoções.

fila = []

fila.append(10)
fila.append(20)
fila.append(30)

print("Primeiro da fila:", fila[0])

if len(fila) > 0:
    fila.pop(0)

if len(fila) > 0:
    print("Novo primeiro:", fila[0])
else:
    print("Fila vazia")

if len(fila) == 0:
    print("A fila está vazia")
else:
    print("A fila não está vazia")