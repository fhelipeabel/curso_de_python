import main, controls


def ver_pessoas():
    if main.ficha_cadastro:
        controls.centralizar("PESSOAS CADASTRADAS")
        for pessoa in main.ficha_cadastro:
            print(f'{pessoa['nome']:<30}{pessoa['idade']:<1} anos')
    else:
        print("Lista vazia. Cadastre uma pessoa primeiro.")
    

def cadastrar():
    controls.centralizar('NOVO CADASTRO')
    main.ficha_cadastro.append({'nome': input("Nome: "), 'idade': input('Idade: ')})