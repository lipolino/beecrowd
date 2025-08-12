"""
Leia um conjunto não determinado de pares de valores M e N (parar quando algum dos valores for menor ou igual a zero).
Para cada par lido, mostre a sequência do menor até o maior e a soma dos inteiros consecutivos entre eles (incluindo o N e M).

Exemplo Saída
2 3 4 5 Sum=14
3 4 5 6 Sum=18

Entrada
O arquivo de entrada contém um número não determinado de valores M e N. A última linha de entrada vai conter um número nulo ou negativo.

Saída
Para cada dupla de valores, imprima a sequência do menor até o maior e a soma deles, conforme exemplo abaixo.
"""

import sys

while True:
    x, y = map(int, input().split())

    soma = 0

    menor = min(x, y)
    maior = max(x, y)

    for i in range(menor, maior + 1):
        if menor > 0:
            print(f"{i}", end=" ")
            soma = soma + i
        else:
            sys.exit()
    print(f"Sum={soma}")

