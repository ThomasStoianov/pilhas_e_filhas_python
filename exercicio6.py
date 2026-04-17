# Exercício 6
# Uma impressora trabalha com um sistema de fila para processar documentos
# enviados para impressão. Cada documento enviado entra no final da fila e será
# impresso na ordem em que chegou.
# • Crie uma fila vazia para representar a fila de impressão.
# • Enfileire três documentos (nomes de arquivos) na fila.
# • Mostre qual documento será impresso primeiro.
# • Desenfileire o primeiro documento e mostre o próximo da fila.
# • Verifique se ainda há documentos na fila após as remoções.

fila = []

fila.append("arquivo1.pdf")
fila.append("trabalho.docx")
fila.append("foto.png")

print("Primeiro a ser impresso:", fila[0])

if len(fila) > 0:
    impresso = fila.pop(0)
    print("Imprimindo:", impresso)

if len(fila) > 0:
    print("Próximo da fila:", fila[0])
else:
    print("Fila vazia")

if len(fila) == 0:
    print("Não há documentos na fila")
else:
    print("Ainda há documentos na fila")