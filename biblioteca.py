LIMITE = 3
acervo = {}
emprestimos = {}
 
def adicionar_livro(titulo, qtd):
    acervo[titulo] = qtd
 
def emprestar(aluno, titulo):
    if acervo.get(titulo, 0) == 0: raise Exception("Livro indisponível.")
    if len(emprestimos.get(aluno, [])) >= LIMITE: raise Exception("Limite atingido.")
    acervo[titulo] -= 1
    emprestimos.setdefault(aluno, []).append(titulo)
    return "Empréstimo realizado."