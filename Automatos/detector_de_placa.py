import re

# Regex para placas antigas (ABC-1234)
PLACA_ANTIGA = r'^[A-Z]{3}-\d{4}$'
# Regex para placas novas (Mercosul): ABC1D23
PLACA_NOVA = r'^[A-Z]{3}\d[A-Z]\d{2}$'

PLACA_PATTERN = re.compile(f'({PLACA_ANTIGA})|({PLACA_NOVA})', re.IGNORECASE)

def valida_placa(placa: str) -> bool:
    return PLACA_PATTERN.fullmatch(placa) is not None

if __name__ == "__main__":
    placa = input("Digite a placa do veículo: ").strip()

    if valida_placa(placa):
        print(f"✅ '{placa}' é uma placa válida (antiga ou Mercosul).")
    else:
        print(f"❌ '{placa}' NÃO é válida. Formatos aceitos: ABC-1234 ou ABC1D23.")
