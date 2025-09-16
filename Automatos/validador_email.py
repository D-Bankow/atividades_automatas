import re

# Aqui você pode listar e adicionar os domínios aceitos 👇
DOMINIOS_PERMITIDOS = ["gmail.com", "outlook.com", "yahoo.com"]

# Monta regex que aceita qualquer domínio da lista
DOMINIOS_REGEX = "|".join(re.escape(d) for d in DOMINIOS_PERMITIDOS)
EMAIL_PATTERN = re.compile(rf'^[A-Za-z0-9._%+\-]+@({DOMINIOS_REGEX})$')

def valida_email(email: str) -> bool:
    return EMAIL_PATTERN.fullmatch(email) is not None


if __name__ == "__main__":
    email = input("Digite um e-mail: ").strip()

    if valida_email(email):
        print(f"✅ '{email}' é válido e pertence a um dos domínios permitidos: {', '.join(DOMINIOS_PERMITIDOS)}")
    else:
        print(f"❌ '{email}' NÃO é válido ou não pertence aos domínios permitidos: {', '.join(DOMINIOS_PERMITIDOS)}")
