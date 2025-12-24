import random
from colorama import Fore, init

init(autoreset=True)

with open("palavras.txt") as arquivo:
    conteudo = arquivo.read()
    palavras = [p.strip() for p in conteudo.split(",")]


def verificarTentativa():
    while True:
        print("")
        tentativa = str(input("Digite a palavra: "))
        numLetras = len(tentativa)

        if numLetras != 5:
            print("a palavra deve ter 5 letras")
        else:
            break

    return tentativa


print(Fore.GREEN + "Letras no lugar certo: verde")
print(Fore.YELLOW + "Letras que estão na palavra mas no lugar errado: amarelo")


while True:
    palavra = random.choice(palavras)

    for i in range(5):
        tentativa = verificarTentativa()
        acertos = 0

        for i in range(0, 5, 1):
            l1 = palavra[i]
            l2 = tentativa[i]

            if l1 == l2.lower():
                print(Fore.GREEN + l2, end=" ")
                acertos += 1
            elif (l2 in palavra):
                print(Fore.YELLOW + l2, end=" ") 
            else:
                print(l2, end=" ")

        if acertos == 5:
            print("")
            print(Fore.BLUE + "Acertou")
            break

    if acertos < 5:
        print("")
        print(Fore.RED + "Perdeu")
        print(f"Resposta: {palavra}")

    acertos = 0

    while True:
        opcao = str(input(("Jogar novamente? (s/n) ")))

        if (opcao == "s") or (opcao == "n"):
            break
        else:
            print("Opção Inválida")

    if opcao.lower() == "n":

        break
