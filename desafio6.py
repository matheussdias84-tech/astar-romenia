# -*- coding: utf-8 -*-
# desafio6.py — desafios da Fase 6 (busca A* de Arad a Bucareste)
#
# Desafio 1: trocar a heurística por zero (vira busca de custo uniforme)
# Desafio 2: rodar a busca a partir de Lugoj, Mehadia e Eforie
# Desafio 3: contar quantas vezes o laço while roda
#
# f(n) = g(n) + h(n)
#   g(n): km já percorridos desde a origem (custo real)
#   h(n): estimativa de km que faltam até Bucareste (heurística)
#   f(n): estimativa do custo total do caminho que passa por n

# Traz os dois dicionários do arquivo mapa.py (que precisa estar na mesma pasta)
from mapa import mapa_romenia, heuristica_bucareste


def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """Igual à da Fase 6, mas devolve também o nº de iterações (Desafio 3).

    Devolve a tupla (caminho, custo, iteracoes).
    Se não houver caminho: (None, infinito, iteracoes).
    """
    # Cada nó é uma tupla (f, g, cidade, caminho).
    # O f fica na posição 0 porque é por ele que a fronteira é ordenada.
    # No começo, a fronteira tem só o nó inicial: g = 0 e f = h(inicio).
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]

    # Conjunto das cidades já expandidas (evita voltar a elas)
    explorados = set()

    # Contador de voltas do while (Desafio 3)
    iteracao = 0

    # Repete enquanto houver nós na fronteira (lista vazia vale como falso)
    while fronteira:
        iteracao = iteracao + 1  # mais uma volta do laço

        # Ordena do menor para o maior f e retira o primeiro (o de menor f)
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Teste de objetivo: feito ao RETIRAR o nó, não ao gerá-lo.
        # É isso que garante que o caminho devolvido é o de menor custo.
        if cidade_atual == objetivo:
            return caminho, g_atual, iteracao

        # Se a cidade já foi expandida por um caminho melhor, descarta este nó
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)  # marca como expandida

        # Gera os filhos: um nó para cada estrada que sai da cidade atual.
        # grafo.get(..., []) devolve lista vazia se a cidade não existir.
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada          # km andados até o vizinho
                novo_f = novo_g + heuristica[vizinho]     # f = g + h
                # caminho + [vizinho] cria uma lista nova (não altera a do pai)
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    # A fronteira esvaziou sem chegar ao objetivo: não existe caminho
    return None, float('inf'), iteracao


def main():
    # ----- Desafio 1: heurística zero -----
    print('--- Desafio 1: heurística zero ---')

    # Dicionário por compreensão: h = 0 para todas as cidades.
    # Com h = 0, f = g, ou seja, a busca de custo uniforme.
    h_zero = {c: 0 for c in mapa_romenia}

    caminho, custo, it = busca_a_estrela('Arad', 'Bucharest', mapa_romenia,
                                         h_zero, mostrar=False)
    print('Caminho:', ' -> '.join(caminho))
    print(f'Custo: {custo} km | iterações: {it}')  # esperado: 418 km, 14 iterações

    # Mesma busca com a heurística de verdade, para comparar as iterações
    caminho, custo, it = busca_a_estrela('Arad', 'Bucharest', mapa_romenia,
                                         heuristica_bucareste, mostrar=False)
    print(f'(com h de verdade: {custo} km | iterações: {it})')  # esperado: 418 km, 6

    # ----- Desafio 2: outras origens -----
    print()
    print('--- Desafio 2: Lugoj, Mehadia e Eforie ---')
    for origem in ['Lugoj', 'Mehadia', 'Eforie']:
        caminho, custo, it = busca_a_estrela(origem, 'Bucharest', mapa_romenia,
                                             heuristica_bucareste, mostrar=False)
        # {origem:<8} alinha à esquerda; {custo:>4} alinha à direita
        print(f'{origem:<8} {custo:>4} km  {" -> ".join(caminho)}')

    # ----- Desafio 3: contar as iterações -----
    print()
    print('--- Desafio 3: contar as iterações ---')
    caminho, custo, it = busca_a_estrela('Arad', 'Bucharest', mapa_romenia,
                                         heuristica_bucareste, mostrar=False)
    # nº de passos = nº de estradas = nº de cidades do caminho - 1
    print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
    print(f'Iterações do laço: {it}')  # esperado: 6


# Só executa main() quando o arquivo é rodado diretamente
# (python desafio6.py), e não quando é importado por outro arquivo.
if __name__ == '__main__':
    main()