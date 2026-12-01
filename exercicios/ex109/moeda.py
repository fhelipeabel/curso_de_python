def moeda(preco = 0, moeda = "R$"):
    return f"{moeda}{preco:.2f}".replace(".", ",")


def aumentar(preco, taxa, show=False):
    res = preco * (1 + taxa / 100)
    return res if show is False else moeda(res)


def diminuir(preco, taxa, show=False):
    res = preco * (1 - taxa / 100)
    return res if show is False else moeda(res)


def metade(preco, show=False):
    res = preco / 2
    return res if show is False else moeda(res)


def dobro(preco, show=False):
    res = preco * 2
    return res if show is False else moeda(res)
