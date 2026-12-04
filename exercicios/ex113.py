def leiaint(msg):
    while True:
        try:
            resp = int(input(msg))
        except (ValueError, TypeError):
            print("\33[31mERRO! Digite um número inteiro válido.\33[m")
        except (KeyboardInterrupt):
            print("\33[31mUsuário preferiu não digitar esse número.\33[m")
        else:
            return resp


def leiareal(msg):
    while True:
        try:
            resp = float(input(msg))
        except ValueError, TypeError:
            print("\33[31mERRO! Digite um número real válido.\33[m")
        except (KeyboardInterrupt):
            print("\33[31mUsuário preferiu não digitar esse número.\33[m")
        else:
            return resp


# Programa Principal
num_inteiro = leiaint("Digite um inteiro: ")
num_real = leiareal("Digite um real: ")
print(f"O valor inteiro digitado foi {num_inteiro} e o real foi {num_real}")