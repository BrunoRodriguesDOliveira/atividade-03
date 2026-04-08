class CarrinhoCompras:
    def __init__(self):
        self.itens = {}
 
    def adicionar(self, produto, preco):
        self.itens[produto] = preco
 
    def remover(self, produto):
        self.itens.pop(produto, None)
 
    def total(self):
        return sum(self.itens.values())