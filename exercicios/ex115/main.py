from time import sleep
import controls, opcoes

ficha_cadastro = []

while True:
    controls.menu("MENU PRINCIPAL")
    try:
        opc = int(input("\033[33mSua opção:\033[m "))
        print('-'*40)
    except:
        print('-'*40)
        print("\033[31mAlgo deu errado... Tente novamente.\033[m"),
        sleep(1)
    else:
        match opc:
            case 1:
                opcoes.ver_pessoas()
            case 2:
                opcoes.cadastrar()
            case 3:
                print('Finalizando o sistema... Até logo!')
                sleep(0.5)
                break
            case _:
                print("\033[31mERRO! Digite uma opção válida!\033[m")
                sleep(1)