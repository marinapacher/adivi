import random

print("### JOGO DE ADIVINHAÇÃO ###")

# Menu de dificuldade
print("Escolha a dificuldade:")
print("1 - Fácil")
print("2 - Médio")
print("3 - Difícil")

opcao = int(input("Digite a opção: "))

# Configuração da dificuldade
if opcao == 1:
    sorteio_max = 10
    tentativas_max = 5
elif opcao == 2:
    sorteio_max = 20
    tentativas_max = 4
elif opcao == 3:
    sorteio_max = 50
    tentativas_max = 3
else:
    print("Opção inválida!")
    exit()

# Sorteio do número
numero = random.randint(0, sorteio_max)

tentativas = 1
errou = True

# Loop do jogo
while tentativas <= tentativas_max:

    print("\nTentativa:", tentativas)

    chute = int(input(f"Digite o seu chute (0 a {sorteio_max}): "))

    if chute == numero:
        print("Parabéns! Você acertou!")
        errou = False
        break

    else:
        print("Errou!")

        # Dicas
        if chute < numero:
            print("Dica: o número sorteado é MAIOR.")
        else:
            print("Dica: o número sorteado é MENOR.")

    tentativas = tentativas + 1

# Final do jogo
if errou == True:
    print("\nO número sorteado era:", numero)

print("### FIM DO JOGO ###")