import re

def substitui_numeros(texto):
    # Substitui qualquer dígito (0-9) por #
    return re.sub(r'\d', '#', texto)

if __name__ == "__main__":
    texto = input("Digite uma frase com números: ")
    resultado = substitui_numeros(texto)
    print("✅ Resultado:", resultado)
