def afnd_pelo_menos_um_a_ou_b(cadeia: str) -> bool:
    """
    AFND que aceita qualquer cadeia não vazia contendo pelo menos um 'a' ou 'b'.
    Retorna True se aceita, False caso contrário.
    """
    # estados possíveis atualmente
    estados_atuais = {'q0'}

    for char in cadeia:
        novos_estados = set()
        for estado in estados_atuais:
            if estado == 'q0':
                if char in {'a', 'b'}:
                    novos_estados.add('q1')  # transição para estado final
                else:
                    novos_estados.add('q0')  # continua no estado inicial
            elif estado == 'q1':
                # uma vez que chegamos em q1, permanecemos em q1 para qualquer símbolo
                novos_estados.add('q1')
        estados_atuais = novos_estados

    # aceita se q1 estiver nos estados atuais
    return 'q1' in estados_atuais


if __name__ == "__main__":
    cadeia = input("Digite uma cadeia: ").strip()
    
    if afnd_pelo_menos_um_a_ou_b(cadeia):
        print("✅ Cadeia aceita! Contém pelo menos um 'a' ou 'b'.")
    else:
        print("❌ Cadeia rejeitada! Não contém 'a' nem 'b'.")
