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


def resumo(preco=0, aumento=10, reducao=5):
    print("-"*30)
    print(f"{"RESUMO DO VALOR":^30}")
    print("-"*30)

    print(f"Preço analisado: \t{moeda(preco).replace(".", ",")}")
    print(f"Dobro do preço: \t{dobro(preco, True).replace(".", ",")}")
    print(f"Metade do preço: \t{metade(preco, True).replace(".", ",")}")
    print(f"{aumento}% de aumento: \t{aumentar(preco, aumento, True).replace(".", ",")}")
    print(f"{reducao}% de redução: \t{diminuir(preco, reducao, True).replace(".", ",")}")
    print("-"*30)