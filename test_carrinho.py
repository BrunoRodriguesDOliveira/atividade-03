import pytest
from carrinho import CarrinhoCompras
 
def test_compras():
    carrinho = CarrinhoCompras()
    carrinho.adicionar("Caderno", 15.00)
    assert carrinho.total() == 15.00
 
def test_remover_adicionar():
    carrinho = CarrinhoCompras()
    carrinho.adicionar("Caneta", 2.50)
    carrinho.adicionar("Caderno", 15.00)
    carrinho.remover("Caneta")
    assert carrinho.total() == 15.00