from dados import ficha_cadastro
from time import sleep
from controls import centralizar
import controls, dados

while True:
    controls.menu("MENU PRINCIPAL")
    opcao = int(input("\033[33mSua opção:\033[m "))
    print('-'*40)
    match opcao:
        case 1:
            centralizar("PESSOAS CADASTRADAS")
            if dados.ficha_cadastro:
                for pessoa in dados.ficha_cadastro:
                    print(f'{pessoa['nome']}{pessoa['idade']:>25}')
            else:
                print("Lista vazia. Cadastre uma pessoa primeiro.")
        case 2:
            centralizar('NOVO CADASTRO')
            dados.ficha_cadastro.append({'nome': input("Nome: "), 'idade': input('Idade: ')})
        case 3:
            print('Finalizando o sistema...')
            sleep(0.5)