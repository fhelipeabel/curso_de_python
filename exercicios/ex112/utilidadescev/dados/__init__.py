def leiadinheiro(txt):
    ok = False
    while True:
        resp = input(txt).strip().replace(",", ".")
        if resp.replace(",", "").replace(".", "").isnumeric():
            return float(resp)
            break
        else:
            print(f"\033[31mERRO! '{resp}' é um preço inválido.\033[m")
b