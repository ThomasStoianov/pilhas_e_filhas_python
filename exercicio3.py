# Exercício 3
# Você foi contratado para desenvolver uma funcionalidade de “Desfazer/Refazer"
# para um editor de texto simples. O editor permite que o usuário escreva palavras
# em um documento, e, caso cometa um erro, pode desfazer a última ação ou
# refazê-la caso mude de ideia.

undo = []
redo = []

undo.append("Oi")
undo.append("tudo")
undo.append("bem")

# desfazer
if len(undo) > 0:
    palavra = undo.pop()
    redo.append(palavra)

# desfazer de novo
if len(undo) > 0:
    palavra = undo.pop()
    redo.append(palavra)

# refazer
if len(redo) > 0:
    palavra = redo.pop()
    undo.append(palavra)

# mostrar resultado final
print("Texto:", " ".join(undo))