import pytest
import biblioteca
 
def setup_function():
    biblioteca.acervo.clear()
    biblioteca.emprestimos.clear()
 
def test_disponivel():
    biblioteca.adicionar_livro("Dom Casmurro", 1)
    assert biblioteca.emprestar("aluno01", "Dom Casmurro") == "Empréstimo realizado."
 
def test_indisponivel():
    biblioteca.adicionar_livro("Dom Casmurro", 0)
    with pytest.raises(Exception, match="indisponível"):
        biblioteca.emprestar("aluno01", "Dom Casmurro")