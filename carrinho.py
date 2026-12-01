from produtos import Produto, ALIQUOTA_PADRAO


class Carrinho:
    def __init__(self):
        self._itens = {}  # nome -> (produto, quantidade)

    def adicionar(self, produto, quantidade=1):
        if not isinstance(produto, Produto):
            raise TypeError("O item deve ser uma instância de Produto.")
        if not isinstance(quantidade, int) or isinstance(quantidade, bool) or quantidade < 1:
            raise ValueError("A quantidade deve ser um inteiro maior ou igual a 1.")
        if produto.nome in self._itens:
            existente, qtd = self._itens[produto.nome]
            self._itens[produto.nome] = (existente, qtd + quantidade)
        else:
            self._itens[produto.nome] = (produto, quantidade)

    def remover(self, nome):
        if nome not in self._itens:
            raise KeyError(nome)
        del self._itens[nome]

    def subtotal(self):
        return round(sum(p.preco * q for p, q in self._itens.values()), 2)

    def total_impostos(self):
        return round(sum(p.imposto() * q for p, q in self._itens.values()), 2)

    def total(self):
        return round(self.subtotal() + self.total_impostos(), 2)

    def economia(self):
        com_aliquota_padrao = sum(
            round(p.preco * ALIQUOTA_PADRAO, 2) * q for p, q in self._itens.values()
        )
        return round(com_aliquota_padrao - self.total_impostos(), 2)

    def __len__(self):
        return sum(q for _, q in self._itens.values())

    def __contains__(self, nome):
        return nome in self._itens
