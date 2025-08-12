"""
Faça um algoritmo para ler um valor A e um valor N.
Imprimir a soma de A + i para cada i com os valores (0 <= i <= N-1).
Enquanto N for negativo ou ZERO, um novo N(apenas N) deve ser lido.

Entrada
A entrada contém somente valores inteiros, podendo ser positivos ou negativos.
Todos os valores estão na mesma linha.

Saída
A saída contém apenas um valor inteiro.
"""

valores = list(map(int, input().split()))
A = valores[0]

for n in valores[1:]:
    if n > 0:
        N = n
        break

soma = 0

for num in range(A, A+N):
    soma += num

print(soma)
