# Exercício 8 - Extra
# Um navegador de internet usa uma pilha para armazenar o histórico de
# navegação. Cada vez que o usuário acessa uma nova página, ela é adicionada
# ao histórico. O usuário pode voltar para a página anterior ou avançar
# novamente.
# • Crie uma pilha para armazenar as páginas visitadas.
# • Empilhe três páginas acessadas pelo usuário.
# • Mostre a última página visitada.
# • O usuário clica no botão "Voltar", então desempilhe a última página
# visitada e mostre a nova página no topo.
# • O usuário decide avançar novamente. Como o histórico de páginas
# acessadas foi modificado, implemente um sistema para refazer a
# navegação caso necessário.

historico = []
avancar = []

historico.append("google.com")
historico.append("youtube.com")
historico.append("github.com")

print("Página atual:", historico[-1])

if len(historico) > 0:
    pagina = historico.pop()
    avancar.append(pagina)

if len(historico) > 0:
    print("Após voltar:", historico[-1])
else:
    print("Sem páginas no histórico")

if len(avancar) > 0:
    pagina = avancar.pop()
    historico.append(pagina)

if len(historico) > 0:
    print("Após avançar:", historico[-1])
else:
    print("Sem páginas no histórico")