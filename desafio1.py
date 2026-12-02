from mapa import mapa_romenia, heuristica_bucareste

# cidades que têm exatamente 1 estrada
for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print(cidade)

for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(cidade)

maior = 0
par = None

for cidade in mapa_romenia:
    for vizinho, custo in mapa_romenia[cidade]:
        if custo > maior:
            maior = custo
            par = (cidade, vizinho)
print(par, maior, "km")



    
    