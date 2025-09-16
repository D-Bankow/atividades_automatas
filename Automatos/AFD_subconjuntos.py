from collections import deque

# AFND de exemplo
estados = {'q0', 'q1'}
alfabeto = {'a', 'b'}
estado_inicial = 'q0'
estados_finais = {'q1'}
delta = {
    ('q0', 'a'): {'q0', 'q1'},
    ('q0', 'b'): {'q0'},
    ('q1', 'a'): {'q1'},
    ('q1', 'b'): {'q1'}
}

def afnd_para_afd(estados, alfabeto, delta, estado_inicial, estados_finais):
    afd_inicial = frozenset([estado_inicial])
    afd_estados = set()
    afd_delta = {}
    afd_finais = set()
    fila = deque([afd_inicial])
    afd_estados.add(afd_inicial)

    while fila:
        estado_atual = fila.popleft()
        for simbolo in alfabeto:
            proximo = set()
            for e in estado_atual:
                proximo |= delta.get((e, simbolo), set())
            proximo_frozen = frozenset(proximo)
            if proximo:
                afd_delta[(estado_atual, simbolo)] = proximo_frozen
                if proximo_frozen not in afd_estados:
                    afd_estados.add(proximo_frozen)
                    fila.append(proximo_frozen)

    for e in afd_estados:
        if e & estados_finais:
            afd_finais.add(e)

    return afd_estados, afd_delta, afd_inicial, afd_finais

# Executa conversão
afd_estados, afd_delta, afd_inicial, afd_finais = afnd_para_afd(estados, alfabeto, delta, estado_inicial, estados_finais)

# Mostra passo a passo
print("=== AFD Equivalente ===\n")
print("Estados do AFD:")
for e in afd_estados:
    print(set(e))

print("\nTransições do AFD:")
for (origem, simbolo), destino in afd_delta.items():
    print(f"{set(origem)} --{simbolo}--> {set(destino)}")

print("\nEstado inicial do AFD:", set(afd_inicial))
print("Estados finais do AFD:", [set(e) for e in afd_finais])
