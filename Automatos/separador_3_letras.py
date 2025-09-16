import re

# Regex: exatamente 3 letras (a-z, A-Z)
pattern = re.compile(r'^[A-Za-zÀ-ÿ]{3}$')

def filtra_tres_letras(palavras):
    return [p for p in palavras if pattern.fullmatch(p)]

if __name__ == "__main__":
    entrada = input("Digite palavras separadas por espaço: ")
    lista = entrada.split()

    resultado = filtra_tres_letras(lista)

    print("✅ Palavras com exatamente 3 letras:", resultado)
