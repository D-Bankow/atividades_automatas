def afd_multiplo_3(binario: str) -> bool:
    """
    AFD que aceita números binários múltiplos de 3.
    Aceita prefixo '0b' e ignora espaços.
    """
    binario = binario.strip()  # remove espaços
    if binario.startswith("0b"):  # remove prefixo binário
        binario = binario[2:]

    if not binario:  # vazio
        print("Entrada vazia!")
        return False

    estado = 'q0'  # estado inicial
    for bit in binario:
        if bit not in {'0', '1'}:
            print(f"Caractere inválido: '{bit}'")
            return False
        if estado == 'q0':
            estado = 'q0' if bit == '0' else 'q1'
        elif estado == 'q1':
            estado = 'q2' if bit == '0' else 'q0'
        elif estado == 'q2':
            estado = 'q1' if bit == '0' else 'q2'

    return estado == 'q0'  # só aceita se resto = 0


if __name__ == "__main__":
    binario = input("Digite um número binário: ")
    if afd_multiplo_3(binario):
        print(f"✅ '{binario}' é múltiplo de 3.")
    else:
        print(f"❌ '{binario}' NÃO é múltiplo de 3.")
