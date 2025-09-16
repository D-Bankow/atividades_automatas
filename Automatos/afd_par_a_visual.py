def afd_par_a_visual(cadeia: str):
    """
    AFD que reconhece cadeias com número par de 'a', mostrando passo a passo os estados.
    """
    estado = 'q0'  # estado inicial
    print(f"Estado inicial: {estado}")

    for i, char in enumerate(cadeia):
        estado_antigo = estado
        if char == 'a':
            estado = 'q1' if estado == 'q0' else 'q0'
        # outros caracteres não alteram o estado

        print(f"Passo {i+1}: leu '{char}' | estado anterior: {estado_antigo} -> estado atual: {estado}")

    # decisão final
    if estado == 'q0':
        print(f"✅ Cadeia aceita! Número de 'a' é par (estado final: {estado}).")
        return True
    else:
        print(f"❌ Cadeia rejeitada! Número de 'a' é ímpar (estado final: {estado}).")
        return False


if __name__ == "__main__":
    cadeia = input("Digite uma cadeia de caracteres: ").strip()
    afd_par_a_visual(cadeia)
