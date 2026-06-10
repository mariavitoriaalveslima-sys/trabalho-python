palavras = []

with open("texto.txt", "r", encoding="utf-8") as arquivo:

    for linha in arquivo:

        palavras_linha = linha.split()

        for palavra in palavras_linha:
            palavras.append(palavra)

print("Palavras encontradas:")
print(palavras)

palavras.sort()

print("\nPalavras em ordem:")
print(palavras)

with open("resultado.txt", "w", encoding="utf-8") as arquivo:

    for palavra in palavras:

        arquivo.write(palavra + "\n")

print("\nArquivo resultado.txt criado com sucesso!")