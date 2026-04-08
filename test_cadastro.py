import pytest
from cadastro import cadastrar_cliente

def test_cadastro_valido():
    resultado = cadastrar_cliente("Maria Silva", "123.456.789-09", "maria@email.com", "(41) 99999-0000")
    assert resultado == "Cliente cadastrado com sucesso."

def test_cadastro_email_invalido():
    with pytest.raises(ValueError, match="E-mail inválido."):
        cadastrar_cliente("Maria Silva", "123.456.789-09", "mariaemail.com", "(41) 99999-0000")