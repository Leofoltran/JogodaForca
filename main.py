import random


palavras = ["python", "teclado", "servidor","programa", "computador", "internet", "desenvolvedor", "algoritmo", "variavel", "função"]
palavra_secreta = random.choice(palavras)
letras_tentadas = []

def ler_letra(mensagem):
    while True:
        letra = input(mensagem).lower()
        if len(letra) == 1 and letra.isalpha():
            return letra
        else:
            print("Por favor, digite apenas uma letra.")

def jogar():
    print("Bem-vindo ao jogo da forca!")
    print("A palavra secreta tem", len(palavra_secreta), "letras.")
    
    letras_acertadas = ["_"] * len(palavra_secreta)
    tentativas = 6
    
    while tentativas > 0 and "_" in letras_acertadas:
        print("\nPalavra:", " ".join(letras_acertadas))
        print("Tentativas restantes:", tentativas)
        print('Tentativas já tentadas:', '||'.join(letras_tentadas))
        
        letra = ler_letra("Digite uma letra: ")
        
        if letra in letras_tentadas:    
            print('Você já tentou essa!')
            continue
        else:
            letras_tentadas.append(letra)

        if letra in palavra_secreta:
            for i in range(len(palavra_secreta)):
                if palavra_secreta[i] == letra:
                    letras_acertadas[i] = letra
            print("Acertou!")
 
        else:
            tentativas -= 1
            print("Errou!")
    
    if "_" not in letras_acertadas:
        print("\nParabéns! Você acertou a palavra:", palavra_secreta)
    else:
        print("\nVocê perdeu! A palavra era:", palavra_secreta)

if __name__ == "__main__":
    jogar()