#Montar o nó de busca (f, g, cidade, caminho) e a fronteira, e fazer à mão a primeira
#expansão do A*: tirar Arad, gerar seus três filhos, ordenar por f e descobrir que o próximo é
#Sibiu

# ----- PASSO 1: importar os dados ----
from mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 2: montar o nó inicial e a fronteira ----
  # Um nó é uma tupla com 4 posições: (f, g, cidade, caminho)
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)

 # ----- PASSO 3: tirar o primeiro nó da fronteira ----
no = fronteira.pop(0) #tira o primeiro item e devolve
f_atual, g_atual, cidade_atual, caminho = no #desempacotamento
print()
print('Nó retirado:', no)
print('  f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual,
      '| caminho =', caminho)
print('Fronteira agora:', fronteira)

# ----- PASSO 4: gerar os filhos (vizinhos) do nó retirado ----
#gear um novo nó para cada estrada que sai da cidade, calculadno o seguinte para cada vizinho:
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
#append acrescenta o novo nó à fronteira(lista)
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

print()
print('Fronteira depois de expandir Arad (ordem de inserção):')
for item in fronteira:
     print('  ', item)

#PASSO 5: ordenar a fronteira pelo f ----
#Nesse passo o algoritmo deve expandir primeiro o de menor f
#Por isso usamos o sort() que ordena a list, do menor para o maior
fronteira.sort(key=lambda no: no[0]) #lamba no:  no[] recebe um nó e devolve a posição 0 dele, o f.
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print('  ', item)

# ----- PASSO 6: o próximo nó a ser expandido ----
proximo = fronteira.pop(0) #POP com a fronteira ordenada anteriormente, tira o nó de menor f.
print()
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0]) #posição 2 do nó é a cidade, posição 0 é o f )
