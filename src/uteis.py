
def valida_entrada():
    while True:
        try:
            valor = int(input("\n-> Digite uma opção:"))
            return valor
        except:
            print(f"\n-> ERRO! Digite uma opção válida! <-")


def valida_opcao(text):
    while True:
        try:
            opcao = input(f"{text}").strip().lower()
            opcao.split()
            if opcao[0] not in ["n", "s"]:
                print(f"\n-> ERRO! Digite uma opção válida! <-")
            else:
                return opcao
        except:
            print(f"\n-> ERRO! Digite uma opção válida! <-")