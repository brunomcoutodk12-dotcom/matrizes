notas = [
    [7, 8, 6],
    [5, 9, 7],
    [8, 6, 10]
]

print("--- Etapa 1: Acesso Direto ---")
print(f"O número 9 está na posição notas[1][1]: {notas[1][1]}\n")

print("--- Etapa 2: Linhas da Matriz ---")
for linha in notas:
    print(linha)
print()

print("--- Etapa 3: Todos os Valores ---")
for i in range(len(notas)):
    for j in range(len(notas[i])):
        print(f"Linha {i}, Coluna {j} -> Nota: {notas[i][j]}")
print()

soma = 0
total_elementos = 0
maior_nota = notas[0][0]

for linha in notas:
    for nota in linha:
        soma += nota
        total_elementos += 1
        if nota > maior_nota:
            maior_nota = nota

media = soma / total_elementos

print("--- Resultados Finais (Etapas 4, 5 e 6) ---")
print(f"Soma total: {soma}")
print(f"Média geral: {media:.2f}")
print(f"Maior valor: {maior_nota}")
