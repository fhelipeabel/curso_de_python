def escreva(txt):
    comprimento = len(txt) + 6
    print(f"\33[42m{"~" * comprimento}")
    print(f"{txt:^{comprimento}}")
    print("~" * comprimento)

def pyhelp(ent):
    print(f"\33[43m{help(ent)}")

while True:
    tituloSistema()
    escreva("SISTEMA DE AJUDA PyHELP")
    escolha = input("\33[mFunção ou Biblioteca > ")
    pyhelp(escolha)