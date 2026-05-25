from time import sleep
from uteis import *
import random
import os

class Sorteio():
    def __init__(self):
        self.filmes = []
        self.contador = len(self.filmes)

    def sortear_filmes(self):
        print("\n-> Bem vindo ao sorteio de Filmes <-\n")

        while True:
            print("\n-> Escolha uma opção abaixo (digite de 1-6):\n")
            print("1. Digitar nomes dos Filmes")
            print("2. Visualizar Lista de Filmes")
            print("3. Sortear um Filme")
            print("4. Excluir Filme da Lista")
            print("5. Apagar lista de Filmes")
            print("6. Sair do Programa")

            entrada = valida_entrada()

            if entrada == 1:
                self.adiciona_filmes()
            elif entrada == 2:
                self.ler_lista()
            elif entrada == 3:
                self.sorteia_lista()
            elif entrada == 4:
                self.deleta_filme()
            elif entrada == 5:
                self.apaga_lista()
            elif entrada == 6:
                text = "\nEncerrando programa...\n"
                for letra in text:
                    print(letra, end="", flush=True)
                    sleep(0.05)
                break
            else:
                print(f"\n-> ERRO! Digite uma opção válida! <-")

    def adiciona_filmes(self):
        while True:
            filme = input(f"\n-> Digite o nome do {self.contador+1}° Filme:").upper()
            self.filmes.append(filme.strip())
            self.contador += 1
            
            escape = valida_opcao("-> Deseja continuar adicionando Filmes a lista (S/N)?")

            if escape[0] == "n":
                with open("filmes.txt", "a", encoding="utf-8") as arquivo:
                    for nome in self.filmes:
                        arquivo.write(nome + "\n")
                    self.filmes.clear()
                break

    def ler_lista(self):
        if os.path.getsize("filmes.txt") == 0:
            sleep(1)
            print("\n-> Lista vazia, adicione Filmes para exibir a lista.")
            sleep(1)
        else:
            print("\n-> Lista de Filmes:")
            with open("filmes.txt", "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    print(f"> {linha.strip().upper()}")
                    sleep(1)

    def sorteia_lista(self):
        if os.path.getsize("filmes.txt") == 0:
            sleep(1)
            print("\n-> Lista vazia, adicione Filmes para exibir a lista.")
            sleep(1)
        else:
            print("\n-> Lendo lista de Filmes...")
            with open("filmes.txt", "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    self.filmes.append(linha.strip().upper())
            sleep(1)

            print("\n-> Embaralhando lista de Filmes...\n")
            random.shuffle(self.filmes)
            sleep(1)

            with open("filmes.txt", "w", encoding="utf-8") as arquivo:
                for filme in self.filmes:
                    arquivo.write(filme + "\n")

            print("-> Sorteando um Filme da lista...")
            sleep(1)
            
            input("\nPressione ENTER para visualizar o filme escolhido...")

            texto = f"\n> O ESCOLHIDO FOI: 🎊 {self.filmes[0].upper()} 🎊 <\n"
            for letra in texto:
                print(letra, end="", flush=True)
                sleep(0.05)
            
            sleep(1)
            self.filmes.clear()

    def deleta_filme(self):
        while True:
            try:
                deletar = input("\n-> Digite o nome do Filme que deseja apagar:").upper()

                sleep(1)
                print("\n-> Procurando Filme na lista...")
                with open("filmes.txt", "r", encoding="utf-8") as arquivo:
                    for linha in arquivo:
                        self.filmes.append(linha.strip().upper())
                sleep(1)

                if deletar in self.filmes:
                    print("\n-> Filme encontrado...")

                    confirmar = valida_opcao("\n-> Deseja realmente apagar este filme da lista (S/N)?")

                    if confirmar == "s":
                        print("\n-> Deletando filme da lista...\n")
                        self.filmes.remove(deletar)

                        with open("filmes.txt", "w", encoding="utf-8") as arquivo:
                            for filme in self.filmes:
                                arquivo.write(filme + "\n")
                        
                        self.filmes.clear()
                        sleep(1)
                        print("-> Filme deletado com sucesso! Voltando para o menu...\n")
                        sleep(1)
                    elif confirmar == "n":
                        sleep(1)
                        print("\n-> Voltando para o menu...\n")
                    break
                else:
                    print("\n-> Filme não encontrado...\n\n-> Voltando para o menu...")
                    sleep(1)    
                    break
            except:
                print("\n-> Erro! Tente novamente!\n")

    def apaga_lista(self):
        if os.path.getsize("filmes.txt") == 0:
            sleep(1)
            print("\n-> Lista vazia, adicione Filmes primeiro!")
            sleep(1)
        else:
            confirmar = valida_opcao("\n-> Deseja realmente apagar a lista de filmes (S/N)?")

            if confirmar == "s":
                print("\n-> Deletando lista...\n")

                with open("filmes.txt", "w", encoding="utf-8") as arquivo:
                    arquivo.write("")
                
                sleep(1)
                print("-> Lista deletada com sucesso! Voltando para o menu...\n")
                sleep(1)
            elif confirmar == "n":
                sleep(1)
                print("\n-> Voltando para o menu...\n")
            

if __name__ == "__main__":
    exec = Sorteio()
    exec.sortear_filmes()
