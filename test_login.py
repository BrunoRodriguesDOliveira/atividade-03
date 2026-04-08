import pytest
from login import login
 
def test_login_correto():
    resultado = login("aluno01", "senha123")
    assert resultado == "Bem-vindo, aluno01!"
 
def test_loginsenha():
    with pytest.raises(ValueError, match="Senha incorreta."):
        login("aluno01", "errada")