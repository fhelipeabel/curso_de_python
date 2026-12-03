def leiadinheiro(txt):
    valido = False
    while not valido:
        resp = input(txt).strip().replace(",", ".")
        if resp.isalpha():
            print(f"\033[0;31mERRO! '{resp}' é um preço inválido.\033[m")
        else:
            valido = True
            return float(resp)