# Exercício 5
# Um consultório odontológico precisa gerenciar a ordem de atendimento dos
# pacientes. Para isso, foi decidido implementar uma fila onde os pacientes são
# chamados na ordem em que chegaram (FIFO – First In, First Out).

fila = []

fila.append("João")
fila.append("Maria")
fila.append("Carlos")

print("Próximo paciente:", fila[0])

if len(fila) > 0:
    atendido = fila.pop(0)
    print("Atendendo:", atendido)

if len(fila) > 0:
    print("Próximo paciente:", fila[0])
else:
    print("Não há pacientes na fila")

if len(fila) == 0:
    print("Fila vazia")
else:
    print("Ainda há pacientes na fila")