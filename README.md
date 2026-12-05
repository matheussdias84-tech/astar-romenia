# astar-romenia

Busca A* de Arad a Bucareste (Russell & Norvig, cap. 3), feita em 6 fases na disciplina **IIA-008 — Inteligência Artificial I**.

**Aluno(a):** Mateus dos Santos

O programa encontra o caminho mais barato entre Arad e Bucareste no mapa rodoviário da Romênia, usando a distância em linha reta até Bucareste como heurística.

## Resultado

```
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
418 km em 4 passos (igual à Figura 3.24 do livro)
```

O caminho por Fagaras tem menos cidades, mas custa 450 km. Por isso a busca em largura e a busca gulosa erram, e o A* acerta.

## Como rodar

Requisito: Python 3 (testado com 3.14). Não há dependências externas.

```bash
git clone https://github.com/matheussdias84-tech/astar-romenia
cd astar-romenia
python a_estrela.py
```


A saída termina com a linha `Conferido: igual ao livro (418 km, 4 passos).`

## A ideia do A*

```
f(n) = g(n) + h(n)
```

| Símbolo | Nome | Significado no mapa |
|---|---|---|
| g(n) | custo do caminho | km já percorridos de Arad até n (estradas reais) |
| h(n) | heurística | km em linha reta de n até Bucareste (estimativa) |
| f(n) | custo estimado total | quanto custaria a viagem inteira passando por n |

A cada rodada o A* retira da **fronteira** o nó de menor f. O **teste de objetivo** é feito ao *retirar* o nó, não ao gerá-lo. É isso que garante o caminho ótimo.

## Estrutura do projeto

| Arquivo | Fase | Conteúdo |
|---|---|---|
| `mapa.py` | 1 | Dados: `mapa_romenia` (grafo) e `heuristica_bucareste` |
| `fase1_explorar.py` | 1 | Navegar nos dados: dict, list, tuple, `for`, f-strings |
| `fase2_caminhos.py` | 2 | Funções, custo de caminho e valores g, h, f |
| `fase3_fronteira.py` | 3 | O nó `(f, g, cidade, caminho)` e a fronteira, à mão |
| `fase4_expandir.py` | 4 | Função `expandir` e conjunto de explorados |
| `fase5_busca.py` | 5 | Laço `while` da busca A* |
| `a_estrela.py` | 6 | Programa completo com rastro, `main()` e teste de regressão |
| `desafio1.py` ... `desafio6.py` | 1–6 | Soluções dos desafios de cada fase |

Cada fase importa os dados de `mapa.py`, então uma fase que dê problema não afeta as anteriores.

## Fases

0. **Ambiente, Git e GitHub:** instalação, criação do repositório, primeiro commit e push.
1. **Navegar nos dados:** como o mapa e a heurística são guardados (dicionários, listas e tuplas).
2. **Custo de caminho e f = g + h:** `custo_da_estrada`, `custo_do_caminho` e a tabela de g, h, f. O caminho por Fagaras custa 450 km e o por Pitesti custa 418 km.
3. **O nó e a fronteira:** primeira expansão feita à mão (`append`, `sort` com `lambda`, `pop(0)`).
4. **Expandir vira função:** `expandir(no, explorados)` com `set` e `continue`, repetida em rodadas.
5. **O laço da busca A\*:** `busca_a_estrela(inicio, objetivo)` com `while` e teste de objetivo.
6. **Programa completo:** grafo e heurística como parâmetros, rastro por iteração, `main()` e `if __name__ == '__main__'`.

## Rastro da busca (Arad → Bucharest)

| # | Expande | g | h | f | Fronteira depois (ordenada por f) |
|---|---|---|---|---|---|
| 1 | Arad | 0 | 366 | 366 | Sibiu(393), Timisoara(447), Zerind(449) |
| 2 | Sibiu | 140 | 253 | 393 | Rimnicu Vilcea(413), Fagaras(415), Timisoara(447), Zerind(449), Oradea(671) |
| 3 | Rimnicu Vilcea | 220 | 193 | 413 | Fagaras(415), Pitesti(417), Timisoara(447), Zerind(449), Craiova(526), Oradea(671) |
| 4 | Fagaras | 239 | 176 | 415 | Pitesti(417), Timisoara(447), Zerind(449), Bucharest(450), Craiova(526), Oradea(671) |
| 5 | Pitesti | 317 | 100 | 417 | Bucharest(418), Timisoara(447), Zerind(449), Bucharest(450), Craiova(526), Craiova(615), Oradea(671) |
| 6 | Bucharest | 418 | 0 | 418 | (objetivo: fim da busca) |

Bucharest entra na fronteira na iteração 4 com f = 450 (via Fagaras), mas só é retirado depois que o de f = 418 (via Pitesti) é gerado e sai primeiro.

## Outras origens

| Origem | Custo | Caminho |
|---|---|---|
| Timisoara | 536 km | Timisoara → Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest |
| Oradea | 429 km | Oradea → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest |
| Craiova | 239 km | Craiova → Pitesti → Bucharest |
| Iasi | 319 km | Iasi → Vaslui → Urziceni → Bucharest |
| Lugoj | 504 km | Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest |
| Mehadia | 434 km | Mehadia → Drobeta → Craiova → Pitesti → Bucharest |
| Eforie | 269 km | Eforie → Hirsova → Urziceni → Bucharest |

## Desafios resolvidos

| Fase | Desafio | Resposta |
|---|---|---|
| 1 | Cidades com 1 estrada | Giurgiu, Eforie e Neamt |
| 1 | Cidades com h < 200 km | Bucharest, Craiova, Eforie, Fagaras, Giurgiu, Hirsova, Pitesti, Rimnicu Vilcea, Urziceni, Vaslui |
| 1 | Estrada mais longa | Fagaras–Bucharest, 211 km |
| 2 | Custo de Arad → Timisoara → Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest | 733 km (f passa de 418 em Timisoara, com 447) |
| 3 | Expandir Sibiu à mão | Rimnicu Vilcea(413), Fagaras(415), Timisoara(447), Zerind(449), Arad(646), Oradea(671). Arad volta porque ainda não há conjunto de explorados |
| 3 | Ordenar por g | Sai Zerind (g = 75). É a busca de custo uniforme |
| 4 | `range(1, 7)` | Na rodada 6 sai Bucharest (f = 418) e o programa continua. Falta o teste de objetivo (Fase 5) |
| 5 | Ordenar só por h | Busca gulosa: 450 km |
| 5 | Teste de objetivo ao gerar o filho | 450 km. A busca para ao gerar Bucharest via Fagaras, antes de Pitesti ser expandido |
| 6 | Heurística zero | Mesmo custo (418 km), mas 14 iterações em vez de 6 (busca de custo uniforme) |
| 6 | Outras origens | Tabela acima |
| 6 | Contar iterações | 6 iterações para Arad → Bucharest |

## Referência

RUSSELL, S.; NORVIG, P. *Inteligência Artificial*. 3. ed. Rio de Janeiro: Elsevier, 2013. Capítulo 3: Resolução de problemas por meio de busca (Figuras 3.2, 3.22 e 3.24).
