import re

def valida_cpf(cpf: str) -> bool:
    # Remove qualquer coisa que não seja dígito
    nums = [int(c) for c in cpf if c.isdigit()]

    # CPF precisa ter 11 dígitos
    if len(nums) != 11:
        return False

    # Rejeita sequências como 11111111111
    if len(set(nums)) == 1:
        return False

    # 1º dígito verificador
    soma = sum(nums[i] * (10 - i) for i in range(9))
    resto = soma % 11
    dv1 = 0 if resto < 2 else 11 - resto
    if nums[9] != dv1:
        return False

    # 2º dígito verificador
    soma = sum(nums[i] * (11 - i) for i in range(10))
    resto = soma % 11
    dv2 = 0 if resto < 2 else 11 - resto
    if nums[10] != dv2:
        return False

    return True


# ---- Programa principal ----
if __name__ == "__main__":
    cpf = input("Digite o CPF (apenas números): ")

    if valida_cpf(cpf):
        # Formata bonitinho para exibir
        nums = ''.join([c for c in cpf if c.isdigit()])
        cpf_formatado = f"{nums[0:3]}.{nums[3:6]}.{nums[6:9]}-{nums[9:11]}"
        print(f"✅ CPF VÁLIDO! ({cpf_formatado})")
    else:
        print("❌ CPF INVÁLIDO!")
