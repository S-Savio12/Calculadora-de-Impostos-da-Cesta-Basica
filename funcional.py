from collections import namedtuple
from functools import reduce

ALIQUOTA_PADRAO = 0.25
ALIQUOTAS = {"cesta_basica": 0.0, "reduzido": 0.10, "padrao": 0.25}
Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1])


def aliquota(categoria):
    if categoria not in ALIQUOTAS:
        raise ValueError(f"Categoria desconhecida: {categoria}")
    return ALIQUOTAS[categoria]


def imposto_item(item):
    return round(round(item.preco * aliquota(item.categoria), 2) * item.quantidade, 2)


def total_impostos(itens):
    return round(sum(map(imposto_item, itens)), 2)


def total_compra(itens):
    subtotal = sum(map(lambda i: i.preco * i.quantidade, itens))
    return round(subtotal + total_impostos(itens), 2)


def filtrar_por_categoria(itens, categoria):
    return list(filter(lambda i: i.categoria == categoria, itens))


def ordenar_por_preco(itens, decrescente=False):
    return sorted(itens, key=lambda i: i.preco, reverse=decrescente)


def economia_total(itens):
    com_padrao = sum(map(lambda i: round(i.preco * ALIQUOTA_PADRAO, 2) * i.quantidade, itens))
    return round(com_padrao - total_impostos(itens), 2)


def criar_calculadora(aliquota_padrao):
    if aliquota_padrao < 0:
        raise ValueError("A alíquota padrão não pode ser negativa.")
    aliquotas = {
        "cesta_basica": 0.0,
        "reduzido": 0.4 * aliquota_padrao,
        "padrao": aliquota_padrao,
    }

    def calcular(item):
        if item.categoria not in aliquotas:
            raise ValueError(f"Categoria desconhecida: {item.categoria}")
        por_unidade = round(item.preco * aliquotas[item.categoria], 2)
        return round(por_unidade * item.quantidade, 2)

    return calcular


def compor(*funcoes):
    # compor(f, g)(x) == f(g(x)); sem funções, devolve a identidade
    return reduce(lambda f, g: lambda x: f(g(x)), funcoes, lambda x: x)


def gerar_relatorio(itens):
    def valor_final(item):
        return item.preco * item.quantidade + imposto_item(item)

    por_categoria = {
        cat: round(sum(map(valor_final, filtrar_por_categoria(itens, cat)), 0.0), 2)
        for cat in ALIQUOTAS
    }
    return {
        "por_categoria": por_categoria,
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens),
    }
