import requests

try:
    acesso = requests.get('https://pudim.com.br/')

except:
    print('\n\033[31mO site Pudim não está acessível no momento.\033[m')
else:
    print('\n\033[32mConsegui acessar o site Pudim com sucesso!\033[m')