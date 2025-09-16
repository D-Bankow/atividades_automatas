def afd_termina_01(cadeia: str) -> bool:
    """
    AFD que aceita cadeias que terminam com '01'.
    Retorna True se aceita, False caso contrário.
    """
    estado = 'q0'  # estado inicial

    for char in cadeia:
        if estado == 'q0':
            if char == '0':
                estado = 'q1'
            # se não for '0', permanece em q0
        elif estado == 'q1':
            if char == '0':
                estado = 'q1'  # continua em q1
            elif char == '1':
                estado = 'q2'
            else:
                estado = 'q0'  # outro caractere reseta
        elif estado == 'q2':
            if char == '0':
                estado = 'q1'
            else:
                estado = 'q0'

    # aceita apenas se terminar em q2
    return estado == 'q2'


if __name__ == "__main__":
    cadeia = input("Digite uma cadeia de 0 e 1: ").strip()
    
    if afd_termina_01(cadeia):
        print("✅ Cadeia aceita! Termina com '01'.")
    else:
        print("❌ Cadeia rejeitada! Não termina com '01'.")
