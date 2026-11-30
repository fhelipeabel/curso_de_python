from time import sleep

def inicioSistema():
    sleep(0.5)
    txt = "SISTEMA DE AJUDA PyHELP"
    print("\033[42m")
    print(f"{"~" * (len(txt) + 4)}")
    print(f"{txt:^{len(txt) + 4}}")
    print(f"{"~" * (len(txt) + 4)}")
    sleep(0.5)

def pyhelp(comando):
    sleep(0.5)
    txt = f"Acessando o manual do comando '{comando}'"
    print("\033[44m")
    print(f"{"~" * (len(txt) + 4)}")
    print(f"{txt:^{len(txt) + 4}}")
    print(f"{"~" * (len(txt) + 4)}")
    sleep(0.5)
    print("\033[45m")
    help(comando)

while True:
    inicioSistema()
    comando = str(input("\033[mFunção ou Biblioteca > ")).strip().lower()
    if comando == "fim":
        break
    pyhelp(comando)